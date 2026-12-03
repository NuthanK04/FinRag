from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, Field


CompanyName = Literal[
    "TCS",
    "Infosys",
    "Wipro",
    "HCLTech",
    "Tech Mahindra"
]


StatementType = Literal[
    "consolidated",
    "standalone"
]


class FinancialMetricResponse(BaseModel):

    company: str
    financial_year: str
    metric: str
    statement_type: str
    value: Decimal
    currency: str
    unit: str
    source: str
    page: int
    evidence: str
    verified: bool


class FinancialSource(BaseModel):

    company: str
    financial_year: str
    metric: str
    value: Decimal
    currency: str
    unit: str
    source: str
    page: int


class FinancialCalculation(BaseModel):

    name: str
    value: float | None = None
    unit: str
    formula: str

    status: Literal[
        "available",
        "unavailable"
    ]

    reason: str | None = None

    sources: list[FinancialSource] = Field(
        default_factory=list
    )


class CompanyFinancialSummary(BaseModel):

    company: str
    financial_year: str
    statement_type: str

    metrics: list[FinancialMetricResponse] = Field(
        default_factory=list
    )

    ratios: list[FinancialCalculation] = Field(
        default_factory=list
    )


class FinancialComparisonRequest(BaseModel):

    companies: list[CompanyName] = Field(
        min_length=2,
        max_length=5
    )

    financial_year: str = Field(
        pattern=r"^20\d{2}-\d{2}$"
    )

    statement_type: StatementType = "consolidated"

    metrics: list[str] = Field(
        default_factory=lambda: [
            "revenue",
            "net_profit",
            "total_assets",
            "total_equity",
            "eps",
            "operating_cash_flow"
        ],
        min_length=1,
        max_length=23
    )


class FinancialComparisonResponse(BaseModel):

    financial_year: str
    statement_type: str
    companies: list[CompanyFinancialSummary]

    warnings: list[str] = Field(
        default_factory=list
    )
