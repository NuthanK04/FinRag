
import os
from pathlib import Path
from qdrant_client import QdrantClient, models

COLLECTION = "financial_documents"

storage = Path(__file__).resolve().parents[2] / "datasets" / "qdrant_storage"

local = QdrantClient(path=str(storage))
cloud = QdrantClient(
    url=os.environ["QDRANT_URL"],
    api_key=os.environ["QDRANT_API_KEY"],
    timeout=120
)

try:
    total = local.count(
        collection_name=COLLECTION,
        exact=True
    ).count

    print(f"Local vectors: {total}")

    if not cloud.collection_exists(COLLECTION):
        cloud.create_collection(
            collection_name=COLLECTION,
            vectors_config=models.VectorParams(
                size=1024,
                distance=models.Distance.COSINE
            )
        )

    offset = None
    uploaded = 0

    while True:
        points, offset = local.scroll(
            collection_name=COLLECTION,
            limit=64,
            offset=offset,
            with_payload=True,
            with_vectors=True
        )

        if not points:
            break

        cloud.upsert(
            collection_name=COLLECTION,
            points=[
                models.PointStruct(
                    id=p.id,
                    vector=p.vector,
                    payload=p.payload
                )
                for p in points
            ],
            wait=True
        )

        uploaded += len(points)
        print(f"Migrated {uploaded}/{total}", flush=True)

        if offset is None:
            break

    remote_total = cloud.count(
        collection_name=COLLECTION,
        exact=True
    ).count

    print(f"Local vectors: {total}")
    print(f"Cloud vectors: {remote_total}")

    if total != remote_total:
        raise RuntimeError("Vector count mismatch")

    print("Migration successful")

finally:
    local.close()
    cloud.close()
