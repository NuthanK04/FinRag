import asyncio
import uuid
from pathlib import Path

from qdrant_client.models import PointStruct

from app.rag.pdf_loader import pdf_loader
from app.rag.text_splitter import text_chunker
from app.rag.vector_store import (
    VectorStore,
    COLLECTION_NAME
)
from app.services.embedding_service import embedding_service


async def ingest_document(file_path: str):

    pages = pdf_loader.load_pdf(file_path)
    chunks = text_chunker.create_chunks(pages)

    print("Pages:", len(pages))
    print("Chunks:", len(chunks))

    store = VectorStore()
    batch_size = 16

    try:

        for start in range(0, len(chunks), batch_size):

            batch = chunks[start:start + batch_size]

            texts = [chunk["text"] for chunk in batch]

            vectors = await embedding_service.generate_embeddings(
                texts
            )

            if len(vectors) != len(batch):
                raise ValueError("Embedding count mismatch")

            points = []

            for chunk, vector in zip(batch, vectors):

                point_id = str(
                    uuid.uuid5(
                        uuid.NAMESPACE_URL,
                        chunk["chunk_id"]
                    )
                )

                points.append(
                    PointStruct(
                        id=point_id,
                        vector=vector,
                        payload=chunk
                    )
                )

            store.client.upsert(
                collection_name=COLLECTION_NAME,
                points=points,
                wait=True
            )

            completed = min(
                start + batch_size,
                len(chunks)
            )

            print(
                f"Indexed {completed}/{len(chunks)} chunks",
                flush=True
            )

        print("Document ingestion completed")

    finally:
        store.close()


if __name__ == "__main__":

    pdf_path = (
        Path(__file__).resolve().parents[3]
        / "datasets"
        / "raw"
        / "TCS-annual-report-2024-2025.pdf"
    )

    asyncio.run(ingest_document(str(pdf_path)))
