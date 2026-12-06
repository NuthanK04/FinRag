from typing import Literal

from app.mcp.api_client import api_client


Company = Literal[
    "TCS",
    "Infosys",
    "Wipro",
    "HCLTech",
    "Tech Mahindra"
]

StatementType = Literal["consolidated", "standalone"]


def register_financial_tools(mcp):

    @mcp.tool(description="List companies with verified financial data.")
    async def list_companies() -> dict:
        return {"data": await api_client.get(
            "/api/v1/financial/companies"
        )}

    @mcp.tool(description="Retrieve verified financial metrics for a company and financial year.")
    async def get_financial_metrics(
        company: Company,
        financial_year: str,
        statement_type: StatementType = "consolidated"
    ) -> dict:
        return {"data": await api_client.get(
            "/api/v1/financial/metrics",
            params={
                "company": company,
                "financial_year": financial_year,
                "statement_type": statement_type
            }
        )}

    @mcp.tool(description="Retrieve a company financial summary with verified metrics and ratios.")
    async def get_financial_summary(
        company: Company,
        financial_year: str,
        statement_type: StatementType = "consolidated"
    ) -> dict:
        return await api_client.get(
            "/api/v1/financial/summary",
            params={
                "company": company,
                "financial_year": financial_year,
                "statement_type": statement_type
            }
        )

    @mcp.tool(description="Calculate financial ratios using verified financial data.")
    async def calculate_ratios(
        company: Company,
        financial_year: str,
        statement_type: StatementType = "consolidated"
    ) -> dict:
        return {"data": await api_client.get(
            "/api/v1/financial/ratios",
            params={
                "company": company,
                "financial_year": financial_year,
                "statement_type": statement_type
            }
        )}

    @mcp.tool(description="Calculate year-over-year financial growth.")
    async def get_financial_growth(
        company: Company,
        financial_year: str,
        statement_type: StatementType = "consolidated"
    ) -> dict:
        return {"data": await api_client.get(
            "/api/v1/financial/growth",
            params={
                "company": company,
                "financial_year": financial_year,
                "statement_type": statement_type
            }
        )}
