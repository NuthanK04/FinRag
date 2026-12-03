import asyncio

from app.rag.retriever import retriever
from app.rag.bm25_search import bm25_search
from app.rag.rank_fusion import rank_fusion
from app.rag.reranker import reranker


class HybridRetriever:

    async def retrieve(
        self,
        question: str,
        top_k: int = 5,
        company: str | None = None,
        financial_year: str | None = None
    ) -> list[dict]:

        candidate_count = max(
            top_k * 4,
            20
        )

        dense_results = await retriever.retrieve(
            question=question,
            top_k=candidate_count,
            company=company,
            financial_year=financial_year
        )

        sparse_results = await asyncio.to_thread(
            bm25_search.search,
            question=question,
            top_k=candidate_count,
            company=company,
            financial_year=financial_year
        )

        fused_results = rank_fusion.fuse(
            dense_results=dense_results,
            sparse_results=sparse_results,
            top_k=candidate_count
        )

        final_results = reranker.rerank(
            question=question,
            documents=fused_results,
            top_k=top_k
        )

        return final_results


hybrid_retriever = HybridRetriever()
