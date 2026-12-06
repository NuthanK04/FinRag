import asyncio
import re
from time import perf_counter
from uuid import uuid4

from app.agents.workflow import agent_workflow
from app.models.agent import AgentResponse


class AgentService:

    TIMEOUT_SECONDS = 900

    def __init__(self):
        self.lock = asyncio.Lock()

    async def ask(self, question: str) -> AgentResponse:
        question = question.strip()

        if len(question) < 3:
            raise ValueError("Question is too short")

        request_id = str(uuid4())
        start = perf_counter()

        async with self.lock:
            result = await asyncio.wait_for(
                agent_workflow.ainvoke({
                    "question": question,
                    "request_id": request_id
                }),
                timeout=self.TIMEOUT_SECONDS
            )

        answer = result.get("answer", "")
        trace = result.get("execution_trace", [])
        response_valid = bool(
            trace and trace[-1].get("response_valid", False)
        )
        validation_passed = result.get("validation_passed", False)
        verified = validation_passed and response_valid

        cited_ids = set(re.findall(r"\[([FRK]\d+)\]", answer))
        sources = []
        seen = set()

        if verified:
            for source in result.get("sources", []):
                sid = source.get("source_id")
                if sid in cited_ids and sid not in seen:
                    sources.append(source)
                    seen.add(sid)
        else:
            answer = "Unable to provide a sufficiently verified answer."

        warnings = []

        if result.get("warnings"):
            warnings.append("Some requested information may be unavailable.")

        if result.get("errors"):
            warnings.append("One or more workflow operations failed.")

        return AgentResponse(
            request_id=request_id,
            question=question,
            answer=answer,
            status=result.get("status", "unavailable") if verified else "validation_failed",
            intent=result.get("intent"),
            companies=result.get("companies", []),
            financial_years=result.get("financial_years", []),
            statement_type=result.get("statement_type"),
            selected_agents=result.get("selected_agents", []),
            completed_agents=result.get("completed_agents", []),
            financial_results=result.get("financial_results", []) if verified else [],
            sources=sources,
            validation_passed=validation_passed,
            response_valid=response_valid,
            execution_trace=trace,
            warnings=warnings,
            duration_ms=round((perf_counter() - start) * 1000, 2)
        )


agent_service = AgentService()
