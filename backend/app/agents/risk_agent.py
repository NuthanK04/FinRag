from time import perf_counter

from app.agents.state import AgentState
from app.agents.risk_classifier import risk_classifier
from app.services.rag_service import rag_service


class RiskAgent:

    async def run(self, state: AgentState):
        start = perf_counter()
        results, sources, warnings, errors = [], [], [], []

        try:
            analysis = dict(state["query_analysis"])

            documents, missing = await rag_service.retrieve_documents(
                state["question"], analysis
            )

            for item in missing:
                warnings.append(f"Unavailable report: {item}")

            for doc in documents:
                text = doc.get("text", "")

                if not text or not doc.get("source") or not doc.get("page"):
                    continue

                categories = risk_classifier.classify(text)

                if not categories:
                    continue

                source = {
                    "source_id": f"K{len(sources) + 1}",
                    "company": doc.get("company"),
                    "financial_year": doc.get("financial_year"),
                    "source": doc["source"],
                    "page": doc["page"],
                    "chunk_id": doc.get("chunk_id"),
                    "score": doc.get("score"),
                    "retrieval_methods": doc.get(
                        "retrieval_methods", []
                    )
                }

                sources.append(source)

                results.append({
                    **source,
                    "categories": categories,
                    "text": text,
                    "severity": "not_assessed",
                    "validation_status": "pending"
                })

            if not results:
                warnings.append(
                    "No classifiable risk evidence retrieved."
                )

        except Exception as exc:
            errors.append(
                f"Risk retrieval failed: {type(exc).__name__}: {exc}"
            )

        status = (
            "failed" if errors
            else "unavailable" if not results
            else "partial" if warnings
            else "completed"
        )

        return {
            "risk_results": results,
            "sources": sources,
            "warnings": warnings,
            "errors": errors,
            "completed_agents": ["risk"],
            "execution_trace": [{
                "agent": "risk",
                "status": status,
                "result_count": len(results),
                "duration_ms": round(
                    (perf_counter() - start) * 1000, 2
                )
            }]
        }


risk_agent = RiskAgent()
