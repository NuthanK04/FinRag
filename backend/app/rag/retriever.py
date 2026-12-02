from app.rag.vector_store import (
    VectorStore,
    COLLECTION_NAME
)
from app.services.embedding_service import embedding_service


class Retriever:

    async def retrieve(
        self,
        question: str,
        top_k: int = 5
    ) -> list[dict]:

        query_vector = await embedding_service.generate_embedding(
            question
        )

        store = VectorStore()

        try:

            results = store.client.query_points(
                collection_name=COLLECTION_NAME,
                query=query_vector,
                limit=top_k,
                with_payload=True
            )

            documents = []

            for point in results.points:

                payload = point.payload or {}

                documents.append({
                    "chunk_id": payload.get("chunk_id"),
                    "source": payload.get("source"),
                    "page": payload.get("page"),
                    "text": payload.get("text"),
                    "score": float(point.score)
                })

            return documents

        finally:
            store.close()


retriever = Retriever()
