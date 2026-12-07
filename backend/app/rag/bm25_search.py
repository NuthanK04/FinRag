import re
from app.core.cache import TTLCache

bm25_index_cache = TTLCache(max_size=5, ttl=900)

from rank_bm25 import BM25Okapi

from app.rag.vector_store import (
    VectorStore,
    COLLECTION_NAME
)

from app.rag.text_cleaner import text_cleaner

from qdrant_client.models import (
    Filter,
    FieldCondition,
    MatchValue
)


class BM25Search:

    @staticmethod
    def tokenize(text: str) -> list[str]:

        return re.findall(
            r"\w+",
            text.lower()
        )

    def load_documents(
        self,
        company=None,
        financial_year=None
    ):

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
                    match=MatchValue(
                        value=financial_year
                    )
                )
            )

        query_filter = (
            Filter(must=conditions)
            if conditions else None
        )

        store = VectorStore()

        documents = []
        offset = None

        try:

            while True:

                points, offset = store.client.scroll(
                    collection_name=COLLECTION_NAME,
                    scroll_filter=query_filter,
                    limit=256,
                    offset=offset,
                    with_payload=True,
                    with_vectors=False
                )

                for point in points:

                    payload = dict(point.payload or {})

                    text = text_cleaner.clean(
                        payload.get("text") or ""
                    )

                    if not text_cleaner.is_valid_chunk(text):
                        continue

                    payload["text"] = text

                    documents.append(payload)

                if offset is None:
                    break

            return documents

        finally:
            store.close()

    def search(
        self,
        question,
        top_k=10,
        company=None,
        financial_year=None
    ):

        query_tokens = self.tokenize(question)

        if not query_tokens:
            return []

        cache_key = (company, financial_year)
        cached = bm25_index_cache.get(cache_key)

        if cached is None:
            documents = self.load_documents(
                company=company,
                financial_year=financial_year
            )

            if not documents:
                return []

            corpus = [
                self.tokenize(doc["text"])
                for doc in documents
            ]

            bm25 = BM25Okapi(corpus)

            bm25_index_cache.set(
                cache_key,
                (documents, bm25)
            )
        else:
            documents, bm25 = cached

        scores = bm25.get_scores(query_tokens)

        ranked_indices = sorted(
            range(len(scores)),
            key=lambda i: scores[i],
            reverse=True
        )

        results = []

        for index in ranked_indices:

            if scores[index] <= 0:
                continue

            document = dict(documents[index])

            document["score"] = float(scores[index])
            document["retrieval_method"] = "bm25"

            results.append(document)

            if len(results) >= top_k:
                break

        return results


bm25_search = BM25Search()
