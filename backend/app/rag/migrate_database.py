import uuid

from qdrant_client.models import (
    PointStruct,
    Filter,
    FieldCondition,
    MatchValue,
    PointIdsList
)

from app.rag.vector_store import (
    VectorStore,
    COLLECTION_NAME
)

OLD_INFOSYS = "infosys-2025-2026.pdf"
NEW_INFOSYS = "Infosys-annual-report-2024-2025.pdf"

OLD_MAHINDRA = "Mahindra-2025-2026.pdf"
TCS_SOURCE = "TCS-annual-report-2024-2025.pdf"


def migrate():

    store = VectorStore()
    client = store.client

    try:

        infosys_points = []
        obsolete_ids = []
        transcript_ids = []

        offset = None

        print("Scanning existing database...")

        while True:

            points, offset = client.scroll(
                collection_name=COLLECTION_NAME,
                limit=128,
                offset=offset,
                with_payload=True,
                with_vectors=False
            )

            for point in points:

                payload = point.payload or {}
                source = payload.get("source")

                if source == OLD_INFOSYS:
                    infosys_points.append(point.id)

                elif source == OLD_MAHINDRA:
                    transcript_ids.append(point.id)

                elif (
                    source == TCS_SOURCE
                    and not payload.get("company")
                ):
                    obsolete_ids.append(point.id)

            if offset is None:
                break

        print("Infosys vectors:", len(infosys_points))
        print("Obsolete TCS vectors:", len(obsolete_ids))
        print("AGM transcript vectors:", len(transcript_ids))

        assert len(infosys_points) == 2774
        assert len(obsolete_ids) == 780
        assert len(transcript_ids) == 67

        print("\nMigrating Infosys vectors...")

        batch_size = 64
        new_ids = []

        for start in range(
            0, len(infosys_points), batch_size
        ):

            batch_ids = infosys_points[
                start:start + batch_size
            ]

            records = client.retrieve(
                collection_name=COLLECTION_NAME,
                ids=batch_ids,
                with_payload=True,
                with_vectors=True
            )

            assert len(records) == len(batch_ids)

            new_points = []

            for record in records:

                payload = dict(record.payload)

                old_chunk_id = payload["chunk_id"]

                assert old_chunk_id.startswith(
                    OLD_INFOSYS + "_"
                )

                new_chunk_id = old_chunk_id.replace(
                    OLD_INFOSYS,
                    NEW_INFOSYS,
                    1
                )

                new_id = str(
                    uuid.uuid5(
                        uuid.NAMESPACE_URL,
                        new_chunk_id
                    )
                )

                payload["chunk_id"] = new_chunk_id
                payload["source"] = NEW_INFOSYS
                payload["company"] = "Infosys"
                payload["financial_year"] = "2024-25"

                new_points.append(
                    PointStruct(
                        id=new_id,
                        vector=record.vector,
                        payload=payload
                    )
                )

                new_ids.append(new_id)

            client.upsert(
                collection_name=COLLECTION_NAME,
                points=new_points,
                wait=True
            )

            print(
                f"Migrated "
                f"{min(start + batch_size, len(infosys_points))}"
                f"/{len(infosys_points)}",
                flush=True
            )

        assert len(set(new_ids)) == 2774

        verified = client.count(
            collection_name=COLLECTION_NAME,
            count_filter=Filter(
                must=[
                    FieldCondition(
                        key="source",
                        match=MatchValue(
                            value=NEW_INFOSYS
                        )
                    ),
                    FieldCondition(
                        key="financial_year",
                        match=MatchValue(
                            value="2024-25"
                        )
                    )
                ]
            ),
            exact=True
        )

        assert verified.count == 2774

        print("\nNew Infosys vectors verified")

        print("Removing old Infosys points...")

        client.delete(
            collection_name=COLLECTION_NAME,
            points_selector=PointIdsList(
                points=infosys_points
            ),
            wait=True
        )

        print("Removing obsolete TCS chunks...")

        client.delete(
            collection_name=COLLECTION_NAME,
            points_selector=PointIdsList(
                points=obsolete_ids
            ),
            wait=True
        )

        print("Removing incorrect AGM transcript...")

        client.delete(
            collection_name=COLLECTION_NAME,
            points_selector=PointIdsList(
                points=transcript_ids
            ),
            wait=True
        )

        total = client.count(
            collection_name=COLLECTION_NAME,
            exact=True
        )

        assert total.count == 11522

        print("\n" + "=" * 60)
        print("DATABASE MIGRATION SUCCESSFUL")
        print("Infosys migrated:", verified.count)
        print("Obsolete TCS removed:", len(obsolete_ids))
        print("AGM transcript removed:", len(transcript_ids))
        print("Remaining vectors:", total.count)
        print("=" * 60)

    finally:
        store.close()


if __name__ == "__main__":
    migrate()
