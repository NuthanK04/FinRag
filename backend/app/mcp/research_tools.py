import re

from app.mcp.api_client import api_client
from app.mcp.financial_tools import Company


def validate_year(financial_year: str):
    if not re.fullmatch(r"20\d{2}-\d{2}", financial_year):
        raise ValueError("Use financial year format YYYY-YY.")

    start = int(financial_year[:4])
    end = int(financial_year[-2:])

    if (start + 1) % 100 != end:
        raise ValueError("Invalid financial year.")


def register_research_tools(mcp):

    @mcp.tool(description="Research a topic using company annual reports and return an evidence-based answer with citations.")
    async def research_annual_reports(
        company: Company,
        financial_year: str,
        topic: str
    ) -> dict:

        validate_year(financial_year)

        topic = topic.strip()

        if not topic or len(topic) > 3000:
            raise ValueError("Topic must contain 1 to 3000 characters.")

        question = (
            f"Explain {company} annual report disclosures "
            f"for FY {financial_year} regarding {topic}."
        )

        return await api_client.post(
            "/api/v1/agent/ask",
            {"question": question}
        )

    @mcp.tool(description="Analyze risks disclosed by a company in its annual report with source citations.")
    async def analyze_company_risks(
        company: Company,
        financial_year: str
    ) -> dict:

        validate_year(financial_year)

        question = (
            f"What risks did {company} report "
            f"for FY {financial_year}?"
        )

        return await api_client.post(
            "/api/v1/agent/ask",
            {"question": question}
        )
