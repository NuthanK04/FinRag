import asyncio
import uuid

from qdrant_client.models import PointStruct

from app.rag.pdf_loader import pdf_loader
from app.rag.text_splitter import text_chunker
from app.rag.text_cleaner import text_cleaner
from app.rag.document_registry import DOCUMENTS, DATASET_PATH
from app.rag.vector_store import VectorStore, COLLECTION_NAME
from app.services.embedding_service import embedding_service


async def ingest_document(store, document):

    company = document["company"]
    financial_year = document["financial_year"]
    filename = document["filename"]

    path = DATASET_PATH / filename

    if not path.is_file():
        raise FileNotFoundError(path)

    print(f"\nProcessing {company} | FY {financial_year}")
    print("=" * 60)

    pages = pdf_loader.load_pdf(str(path))
    chunks = text_chunker.create_chunks(pages)

    valid_chunks = []

    for chunk in chunks:

        chunk["text"] = text_cleaner.clean(chunk["text"])

        if not text_cleaner.is_valid_chunk(chunk["text"]):
            continue

        chunk["company"] = company
        chunk["financial_year"] = financial_year
        chunk["document_type"] = "annual_report"

        valid_chunks.append(chunk)

    print("Pages:", len(pages))
    print("Original chunks:", len(chunks))
    print("Valid chunks:", len(valid_chunks))

    batch_size = 16
    indexed = 0
    reused = 0

    for start in range(0, len(valid_chunks), batch_size):

        batch = valid_chunks[start:start + batch_size]

        ids = [
            str(uuid.uuid5(
                uuid.NAMESPACE_URL,
                chunk["chunk_id"]
            ))
            for chunk in batch
        ]

        existing = store.client.retrieve(
            collection_name=COLLECTION_NAME,
            ids=ids,
            with_payload=True,
            with_vectors=False
        )

        existing_ids = {
            str(point.id): point for point in existing
        }

        new_chunks = []
        new_ids = []

        for chunk, point_id in zip(batch, ids):

            if point_id in existing_ids:

                store.client.set_payload(
                    collection_name=COLLECTION_NAME,
                    payload={
                        "company": company,
                        "financial_year": financial_year,
                        "document_type": "annual_report"
                    },
                    points=[point_id],
                    wait=True
                )

                reused += 1

            else:

                new_chunks.append(chunk)
                new_ids.append(point_id)

        if new_chunks:

            vectors = await embedding_service.generate_embeddings(
                [chunk["text"] for chunk in new_chunks]
            )

            if len(vectors) != len(new_chunks):
                raise ValueError("Embedding count mismatch")

            points = [
                PointStruct(
                    id=point_id,
                    vector=vector,
                    payload=chunk
                )
                for point_id, vector, chunk in zip(
                    new_ids, vectors, new_chunks
                )
            ]

            store.client.upsert(
                collection_name=COLLECTION_NAME,
                points=points,
                wait=True
            )

            indexed += len(points)

        completed = min(start + batch_size, len(valid_chunks))

        print(
            f"{company}: {completed}/{len(valid_chunks)} "
            f"| New: {indexed} | Reused: {reused}",
            flush=True
        )

    print(f"\n{company} ingestion completed")


async def main():

    missing = [
        doc["filename"]
        for doc in DOCUMENTS
        if not (DATASET_PATH / doc["filename"]).is_file()
    ]

    if missing:
        raise FileNotFoundError(f"Missing documents: {missing}")

    store = VectorStore()

    try:

        for document in DOCUMENTS:
            await ingest_document(store, document)

        result = store.client.count(
            collection_name=COLLECTION_NAME,
            exact=True
        )

        print("\nALL DOCUMENTS INDEXED SUCCESSFULLY")
        print("Total stored vectors:", result.count)

    finally:
        store.close()


if __name__ == "__main__":
    asyncio.run(main())
