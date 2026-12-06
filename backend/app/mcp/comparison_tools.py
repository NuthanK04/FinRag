from app.mcp.api_client import api_client
from app.mcp.financial_tools import Company, StatementType
from app.models.financial import FinancialComparisonRequest


def register_comparison_tools(mcp):

    @mcp.tool(description="Compare verified financial metrics across two to five companies for the same financial year.")
    async def compare_companies(
        companies: list[Company],
        financial_year: str,
        metrics: list[str] | None = None,
        statement_type: StatementType = "consolidated"
    ) -> dict:

        if len(set(companies)) != len(companies):
            raise ValueError("Duplicate companies are not allowed.")

        payload = {
            "companies": companies,
            "financial_year": financial_year,
            "statement_type": statement_type
        }

        if metrics is not None:
            payload["metrics"] = metrics

        request = FinancialComparisonRequest(**payload)

        return await api_client.post(
            "/api/v1/financial/compare",
            request.model_dump(mode="json")
        )

    @mcp.tool(description="Retrieve verified historical values of a financial metric across available financial years.")
    async def get_financial_history(
        company: Company,
        metric: str,
        statement_type: StatementType = "consolidated"
    ) -> dict:

        metric = metric.strip().lower()

        if not metric:
            raise ValueError("Metric cannot be empty.")

        return {
            "data": await api_client.get(
                "/api/v1/financial/history",
                params={
                    "company": company,
                    "metric": metric,
                    "statement_type": statement_type
                }
            )
        }
