from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    String,
    Integer,
    Numeric,
    Boolean,
    Text,
    DateTime,
    UniqueConstraint,
    CheckConstraint,
    func
)

from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class FinancialMetric(Base):

    __tablename__ = "financial_metrics"

    __table_args__ = (
        UniqueConstraint(
            "company",
            "financial_year",
            "metric",
            "statement_type",
            "currency",
            "unit",
            "source",
            "page",
            name="uq_financial_metric_source"
        ),
        CheckConstraint(
            "page > 0",
            name="ck_positive_page"
        ),
        CheckConstraint(
            "statement_type IN ('consolidated', 'standalone')",
            name="ck_statement_type"
        )
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    company: Mapped[str] = mapped_column(
        String(100),
        index=True
    )

    financial_year: Mapped[str] = mapped_column(
        String(10),
        index=True
    )

    metric: Mapped[str] = mapped_column(
        String(100),
        index=True
    )

    statement_type: Mapped[str] = mapped_column(
        String(30)
    )

    value: Mapped[Decimal] = mapped_column(
        Numeric(30, 6)
    )

    currency: Mapped[str] = mapped_column(
        String(10),
        default="INR"
    )

    unit: Mapped[str] = mapped_column(
        String(30)
    )

    source: Mapped[str] = mapped_column(
        String(255)
    )

    page: Mapped[int] = mapped_column(
        Integer
    )

    evidence: Mapped[str] = mapped_column(
        Text
    )

    verified: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        server_default="false",
        index=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )
