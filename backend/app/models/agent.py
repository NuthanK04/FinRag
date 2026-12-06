from typing import Any, Literal

from pydantic import BaseModel, Field


class AgentRequest(BaseModel):

    question: str = Field(
        min_length=3,
        max_length=4000
    )


class AgentSource(BaseModel):

    source_id: str
    company: str
    financial_year: str
    source: str
    page: int = Field(gt=0)

    metric: str | None = None
    chunk_id: str | None = None
    score: float | None = None

    retrieval_methods: list[str] = Field(
        default_factory=list
    )


class AgentExecutionTrace(BaseModel):

    agent: str
    status: str

    duration_ms: float = 0

    result_count: int | None = None
    validation_passed: bool | None = None
    response_valid: bool | None = None
    llm_used: bool | None = None
    retries: int | None = None


class AgentResponse(BaseModel):

    request_id: str
    question: str
    answer: str
    status: str

    intent: str | None = None

    companies: list[str] = Field(default_factory=list)
    financial_years: list[str] = Field(default_factory=list)

    statement_type: str | None = None

    selected_agents: list[str] = Field(default_factory=list)
    completed_agents: list[str] = Field(default_factory=list)

    financial_results: list[dict[str, Any]] = Field(
        default_factory=list
    )

    sources: list[AgentSource] = Field(
        default_factory=list
    )

    validation_passed: bool = False
    response_valid: bool = False

    execution_trace: list[AgentExecutionTrace] = Field(
        default_factory=list
    )

    warnings: list[str] = Field(default_factory=list)

    duration_ms: float


class AgentHealthResponse(BaseModel):

    status: Literal["ready", "unavailable"]
    service: str
    workflow: str


class AgentCapabilitiesResponse(BaseModel):

    agents: list[str]
    capabilities: list[str]
    companies: list[str]
    models: dict[str, str]
