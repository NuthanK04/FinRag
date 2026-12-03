from decimal import Decimal

from app.financial.financial_repository import (
    financial_repository
)


class ConsistencyChecker:

    def validate_company(self, company, financial_year):

        records = financial_repository.get_metrics(
            company=company,
            financial_year=financial_year,
            statement_type="consolidated",
            verified_only=True
        )

        metrics = {}

        for record in records:

            name = record["metric"]
            value = Decimal(record["value"])

            if name in metrics and metrics[name] != value:
                raise ValueError(f"Conflicting metric: {name}")

            metrics[name] = value

        checks = {
            "assets_reconciliation": (
                metrics["current_assets"]
                + metrics["non_current_assets"]
                == metrics["total_assets"]
            ),

            "balance_sheet_equation": (
                metrics["total_equity"]
                + metrics["current_liabilities"]
                + metrics["non_current_liabilities"]
                == metrics["total_assets"]
            )
        }

        return {
            "company": company,
            "financial_year": financial_year,
            "checks": checks,
            "valid": all(checks.values())
        }


consistency_checker = ConsistencyChecker()
