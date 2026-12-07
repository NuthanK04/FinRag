import re
from time import perf_counter

from app.agents.state import AgentState
from app.rag.query_understanding import query_understanding


class SupervisorAgent:

    FINANCIAL_KEYWORDS = {
        "revenue",
        "profit",
        "margin",
        "assets",
        "liabilities",
        "equity",
        "debt",
        "cash flow",
        "eps",
        "roe",
        "roa",
        "ratio",
        "growth",
        "financial performance",
        "profitability",
        "earnings",
        "liquidity",
        "valuation"
    }

    RISK_KEYWORDS = {
        "risk",
        "risks",
        "challenges",
        "threats",
        "uncertainty",
        "cybersecurity",
        "competition",
        "regulatory",
        "exposure"
    }

    RESEARCH_KEYWORDS = {
        "strategy",
        "business",
        "outlook",
        "management",
        "operations",
        "innovation",
        "expansion",
        "initiatives",
        "explain",
        "summarize",
        "overview",
        "annual report",
        "why"
    }

    @staticmethod
    def contains_keyword(question, keywords):

        return any(
            re.search(
                rf"\b{re.escape(keyword)}\b",
                question,
                re.IGNORECASE
            )
            for keyword in keywords
        )

    def run(self, state: AgentState):

        start = perf_counter()

        question = state["question"]

        analysis = query_understanding.analyze(
            question
        )

        companies = analysis.get("companies", [])
        financial_years = analysis.get(
            "financial_years", []
        )
        metrics = analysis.get("metrics", [])

        intent = analysis.get(
            "intent", "financial_lookup"
        )

        statement_type = (
            analysis.get("statement_type")
            or "consolidated"
        )

        selected_agents = []
        warnings = []

        financial_required = (
            bool(metrics)
            or intent == "financial_calculation"
            or self.contains_keyword(
                question,
                self.FINANCIAL_KEYWORDS
            )
        )

        # Qualitative growth routing
        qualitative_growth = any(
            phrase in question.lower()
            for phrase in (
                "growth opportunities",
                "growth prospects",
                "expansion opportunities",
            )
        )
        explicit_calculation = any(
            phrase in question.lower()
            for phrase in ("growth rate", "growth percentage", "calculate growth")
        )

        if qualitative_growth and not metrics and intent != "financial_calculation" and not explicit_calculation:
            financial_required = False


        risk_required = (
            intent == "risk_analysis"
            or self.contains_keyword(
                question,
                self.RISK_KEYWORDS
            )
        )

        research_required = (
            intent == "summary"
            or self.contains_keyword(
                question,
                self.RESEARCH_KEYWORDS
            )
        )

        if financial_required:
            selected_agents.append("financial")

        if research_required:
            selected_agents.append("research")

        if risk_required:
            selected_agents.append("risk")

        if not selected_agents:
            selected_agents.append("research")

        if not companies:
            warnings.append(
                "No specific company identified."
            )

        if financial_required and not financial_years:
            warnings.append(
                "No financial year specified. "
                "The financial agent must resolve "
                "the period before calculating."
            )

        if len(financial_years) > 1:
            warnings.append(
                "Multiple financial years detected. "
                "Results must preserve each period."
            )

        duration = round(
            (perf_counter() - start) * 1000,
            2
        )

        return {
            "query_analysis": analysis,
            "companies": companies,
            "financial_years": financial_years,
            "metrics": metrics,
            "statement_type": statement_type,
            "intent": intent,
            "selected_agents": selected_agents,
            "warnings": warnings,
            "execution_trace": [
                {
                    "agent": "supervisor",
                    "status": "completed",
                    "selected_agents": selected_agents,
                    "duration_ms": duration
                }
            ],
            "status": "processing"
        }


supervisor_agent = SupervisorAgent()
