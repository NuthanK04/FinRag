from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert

from app.database.connection import SessionLocal
from app.database.financial_model import FinancialMetric
from app.financial.financial_validator import financial_validator


class FinancialRepository:

    def save(self, record):

        validation = financial_validator.validate(record)

        if not validation["valid"]:
            raise ValueError(validation["errors"])

        values = record.model_dump()

        # Extraction alone cannot establish verification.
        values["verified"] = False

        with SessionLocal.begin() as db:

            statement = insert(
                FinancialMetric
            ).values(**values)

            statement = statement.on_conflict_do_nothing(
                constraint="uq_financial_metric_source"
            ).returning(FinancialMetric.id)

            record_id = db.execute(
                statement
            ).scalar_one_or_none()

            return record_id

    def get_metrics(
        self,
        company=None,
        financial_year=None,
        metric=None,
        statement_type=None,
        verified_only=True
    ):

        with SessionLocal() as db:

            query = select(FinancialMetric)

            if company:
                query = query.where(
                    FinancialMetric.company == company
                )

            if financial_year:
                query = query.where(
                    FinancialMetric.financial_year
                    == financial_year
                )

            if metric:
                query = query.where(
                    FinancialMetric.metric == metric
                )

            if statement_type:
                query = query.where(
                    FinancialMetric.statement_type
                    == statement_type
                )

            if verified_only:
                query = query.where(
                    FinancialMetric.verified.is_(True)
                )

            query = query.order_by(
                FinancialMetric.company,
                FinancialMetric.financial_year.desc(),
                FinancialMetric.metric
            )

            records = db.scalars(query).all()

            return [
                {
                    "id": record.id,
                    "company": record.company,
                    "financial_year": record.financial_year,
                    "metric": record.metric,
                    "statement_type": record.statement_type,
                    "value": str(record.value),
                    "currency": record.currency,
                    "unit": record.unit,
                    "source": record.source,
                    "page": record.page,
                    "evidence": record.evidence,
                    "verified": record.verified
                }
                for record in records
            ]


financial_repository = FinancialRepository()
