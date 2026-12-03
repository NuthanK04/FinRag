from qdrant_client.models import (
    Filter,
    FieldCondition,
    MatchValue
)

from app.rag.vector_store import (
    VectorStore,
    COLLECTION_NAME
)

from app.rag.text_cleaner import text_cleaner
from app.services.embedding_service import embedding_service


class Retriever:

    async def retrieve(
        self,
        question: str,
        top_k: int = 5,
        company: str | None = None,
        financial_year: str | None = None
    ) -> list[dict]:

        query_vector = await embedding_service.generate_embedding(
            question
        )

        conditions = []

        if company:
            conditions.append(
                FieldCondition(
                    key="company",
                    match=MatchValue(value=company)
                )
            )

        if financial_year:
            conditions.append(
                FieldCondition(
                    key="financial_year",
                    match=MatchValue(value=financial_year)
                )
            )

        query_filter = (
            Filter(must=conditions)
            if conditions else None
        )

        store = VectorStore()

        try:

            results = store.client.query_points(
                collection_name=COLLECTION_NAME,
                query=query_vector,
                query_filter=query_filter,
                limit=top_k * 4,
                with_payload=True
            )

            documents = []
            seen_texts = set()

            for point in results.points:

                payload = point.payload or {}

                text = text_cleaner.clean(
                    payload.get("text") or ""
                )

                if not text_cleaner.is_valid_chunk(text):
                    continue

                if text in seen_texts:
                    continue

                seen_texts.add(text)

                documents.append({
                    "chunk_id": payload.get("chunk_id"),
                    "company": payload.get("company"),
                    "financial_year": payload.get("financial_year"),
                    "source": payload.get("source"),
                    "page": payload.get("page"),
                    "text": text,
                    "score": float(point.score)
                })

                if len(documents) >= top_k:
                    break

            return documents

        finally:
            store.close()


retriever = Retriever()
