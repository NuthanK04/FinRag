from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, Field


class FinancialRecord(BaseModel):

    company: str
    financial_year: str

    metric: str

    statement_type: Literal[
        "consolidated",
        "standalone"
    ]

    value: Decimal

    currency: str = "INR"
    unit: str = "crore"

    source: str
    page: int = Field(gt=0)

    evidence: str

    verified: bool = False
