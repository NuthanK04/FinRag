from decimal import Decimal
from app.services.financial_service import financial_service


class FinancialOutputValidator:

    def __init__(self):
        self.service = financial_service

    @staticmethod
    def source_key(source):
        return (
            source["company"],
            source["financial_year"],
            source["metric"],
            Decimal(str(source["value"])),
            source["currency"],
            source["unit"],
            source["source"],
            source["page"]
        )

    def validate(self, state):
        errors, warnings = [], []
        metrics_checked = 0
        calculations_checked = 0

        try:
            citation_keys = {
                self.source_key(s)
                for s in state.get("sources", [])
                if s.get("source_id", "").startswith("F")
            }

            for result in state.get("financial_results", []):
                company = result["company"]
                year = result["financial_year"]
                statement = result["statement_type"]

                label = f"{company} {year}"

                if state.get("companies") and company not in state["companies"]:
                    errors.append(f"{label}: Unexpected company")

                if state.get("financial_years") and year not in state["financial_years"]:
                    errors.append(f"{label}: Unexpected year")

                if state.get("statement_type") and statement != state["statement_type"]:
                    errors.append(f"{label}: Unexpected statement type")

                records = self.service.get_metrics(
                    company=company,
                    financial_year=year,
                    statement_type=statement
                )

                for item in result.get("metrics", []):
                    metrics_checked += 1

                    expected = self.service.select_metric(
                        records,
                        item["metric"],
                        unit=item["unit"]
                    ).model_dump(mode="json")

                    if item != expected:
                        errors.append(
                            f"{label}: Metric mismatch: {item['metric']}"
                        )

                    if self.source_key(item) not in citation_keys:
                        errors.append(
                            f"{label}: Missing financial citation"
                        )

                for category, method in [
                    ("ratios", self.service.get_ratios),
                    ("growth", self.service.get_growth)
                ]:
                    items = result.get(category, [])

                    if not items:
                        continue

                    expected_items = {
                        item.name: item.model_dump(mode="json")
                        for item in method(
                            company=company,
                            financial_year=year,
                            statement_type=statement
                        )
                    }

                    for item in items:
                        calculations_checked += 1
                        name = item["name"]
                        expected = expected_items.get(name)

                        if expected is None or item != expected:
                            errors.append(
                                f"{label}: Calculation mismatch: {name}"
                            )

                        for source in item.get("sources", []):
                            if self.source_key(source) not in citation_keys:
                                errors.append(
                                    f"{label}: Missing citation for {name}"
                                )

                        if item.get("status") == "unavailable":
                            warnings.append(
                                f"{label}: {name} unavailable"
                            )

        except Exception as exc:
            errors.append(
                f"Financial validation failed: {type(exc).__name__}: {exc}"
            )

        return {
            "valid": not errors,
            "metrics_checked": metrics_checked,
            "calculations_checked": calculations_checked,
            "errors": errors,
            "warnings": warnings
        }


financial_output_validator = FinancialOutputValidator()
