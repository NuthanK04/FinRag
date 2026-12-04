import asyncio
from app.rag.retriever import retriever
from app.rag.bm25_search import bm25_search
from app.rag.rank_fusion import rank_fusion
from app.rag.reranker import reranker
from app.rag.query_optimizer import optimize_query


class HybridRetriever:
    async def retrieve(self, question: str, top_k: int = 5,
                       company: str | None = None,
                       financial_year: str | None = None) -> list[dict]:
        query = optimize_query(question, company, financial_year)
        candidate_count = max(top_k * 8, 40)
        dense = await retriever.retrieve(question=query, top_k=candidate_count,
                                         company=company, financial_year=financial_year)
        sparse = await asyncio.to_thread(bm25_search.search, question=query,
                                         top_k=candidate_count, company=company,
                                         financial_year=financial_year)
        fused = rank_fusion.fuse(dense_results=dense, sparse_results=sparse,
                                top_k=candidate_count)
        return reranker.rerank(question=query, documents=fused, top_k=top_k)


hybrid_retriever = HybridRetriever()
