from typing import TypedDict, Annotated, Any
from operator import add


class AgentState(TypedDict, total=False):

    # User request
    question: str
    request_id: str

    # Query understanding
    query_analysis: dict[str, Any]
    companies: list[str]
    financial_years: list[str]
    metrics: list[str]
    statement_type: str
    intent: str

    # Agent routing
    selected_agents: list[str]
    completed_agents: Annotated[list[str], add]

    # Agent outputs
    research_results: list[dict[str, Any]]
    financial_results: list[dict[str, Any]]
    risk_results: list[dict[str, Any]]

    # Supporting evidence
    sources: Annotated[list[dict[str, Any]], add]

    # Validation
    validation_results: dict[str, Any]
    validation_passed: bool

    # Execution tracking
    execution_trace: Annotated[list[dict[str, Any]], add]
    warnings: Annotated[list[str], add]
    errors: Annotated[list[str], add]

    # Final response
    answer: str
    status: str
