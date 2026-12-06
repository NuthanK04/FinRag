from app.mcp.research_tools import register_research_tools
from app.mcp.comparison_tools import register_comparison_tools
from app.mcp.financial_tools import register_financial_tools
from mcp.server.fastmcp import FastMCP

from app.mcp.config import mcp_config
from app.mcp.api_client import api_client


mcp = FastMCP(
    mcp_config.SERVER_NAME,
    instructions=(
        "FinRAG provides evidence-based financial intelligence "
        "using verified financial data and annual reports. "
        "Preserve financial years, units and source citations. "
        "Do not invent missing financial information."
    )
)


@mcp.tool(description="Check FinRAG backend availability.")
async def get_finrag_health() -> dict:
    return await api_client.get("/api/v1/agent/health")


@mcp.tool(description="Discover supported companies and capabilities.")
async def get_finrag_capabilities() -> dict:
    return await api_client.get("/api/v1/agent/capabilities")


@mcp.tool(description="Ask financial, research or company risk questions.")
async def ask_finrag(question: str) -> dict:
    question = question.strip()

    if len(question) < 3 or len(question) > 4000:
        raise ValueError(
            "Question must contain between 3 and 4000 characters."
        )

    return await api_client.post(
        "/api/v1/agent/ask",
        {"question": question}
    )


register_financial_tools(mcp)


register_comparison_tools(mcp)


register_research_tools(mcp)


if __name__ == "__main__":
    mcp.run(transport="stdio")
