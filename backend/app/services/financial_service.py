from decimal import Decimal

from app.financial.financial_repository import financial_repository
from app.financial.calculator import financial_calculator

from app.models.financial import (
    FinancialMetricResponse,
    FinancialSource,
    FinancialCalculation,
    CompanyFinancialSummary,
    FinancialComparisonRequest,
    FinancialComparisonResponse
)


class FinancialService:

    def __init__(self):
        self.repository = financial_repository
        self.calculator = financial_calculator

    @staticmethod
    def previous_year(financial_year):

        start, end = financial_year.split("-")
        start = int(start)

        if int(end) != (start + 1) % 100:
            raise ValueError("Invalid financial year")

        return f"{start - 1}-{start % 100:02d}"

    def get_companies(self):

        records = self.repository.get_metrics(
            verified_only=True
        )

        companies = {}

        for record in records:

            company = record["company"]

            if company not in companies:
                companies[company] = {
                    "company": company,
                    "financial_years": set(),
                    "statement_types": set(),
                    "verified_records": 0
                }

            companies[company]["financial_years"].add(
                record["financial_year"]
            )

            companies[company]["statement_types"].add(
                record["statement_type"]
            )

            companies[company]["verified_records"] += 1

        result = []

        for company in companies.values():

            company["financial_years"] = sorted(
                company["financial_years"],
                reverse=True
            )

            company["statement_types"] = sorted(
                company["statement_types"]
            )

            result.append(company)

        return result

    def get_metrics(
        self,
        company=None,
        financial_year=None,
        metric=None,
        statement_type="consolidated"
    ):

        records = self.repository.get_metrics(
            company=company,
            financial_year=financial_year,
            metric=metric,
            statement_type=statement_type,
            verified_only=True
        )

        return [
            FinancialMetricResponse(**record)
            for record in records
        ]

    @staticmethod
    def select_metric(records, metric, unit="crore"):

        matches = [
            record for record in records
            if record.metric == metric
            and record.currency == "INR"
            and record.unit == unit
        ]

        if not matches:
            raise ValueError(
                f"Missing verified metric: {metric}"
            )

        values = {record.value for record in matches}

        if len(values) > 1:
            raise ValueError(
                f"Conflicting verified values: {metric}"
            )

        return matches[0]

    @staticmethod
    def create_source(record):

        return FinancialSource(
            company=record.company,
            financial_year=record.financial_year,
            metric=record.metric,
            value=record.value,
            currency=record.currency,
            unit=record.unit,
            source=record.source,
            page=record.page
        )

    def calculate(
        self,
        name,
        formula,
        unit,
        function,
        requirements
    ):

        sources = []
        values = []

        try:

            for records, metric in requirements:

                record = self.select_metric(
                    records, metric
                )

                sources.append(
                    self.create_source(record)
                )

                values.append(record.value)

            result = function(*values)

            return FinancialCalculation(
                name=name,
                value=float(result),
                unit=unit,
                formula=formula,
                status="available",
                sources=sources
            )

        except (ValueError, ArithmeticError) as error:

            return FinancialCalculation(
                name=name,
                value=None,
                unit=unit,
                formula=formula,
                status="unavailable",
                reason=str(error),
                sources=sources
            )

    def get_ratios(
        self,
        company,
        financial_year,
        statement_type="consolidated"
    ):

        current = self.get_metrics(
            company=company,
            financial_year=financial_year,
            statement_type=statement_type
        )

        previous = self.get_metrics(
            company=company,
            financial_year=self.previous_year(
                financial_year
            ),
            statement_type=statement_type
        )

        ratios = [

            self.calculate(
                "net_profit_margin",
                "Net profit / Revenue * 100",
                "percent",
                self.calculator.net_profit_margin,
                [
                    (current, "net_profit"),
                    (current, "revenue")
                ]
            ),

            self.calculate(
                "current_ratio",
                "Current assets / Current liabilities",
                "ratio",
                self.calculator.current_ratio,
                [
                    (current, "current_assets"),
                    (current, "current_liabilities")
                ]
            ),

            self.calculate(
                "return_on_equity",
                "Net profit / Average total equity * 100",
                "percent",
                lambda profit, equity, old_equity:
                    self.calculator.return_on_equity(
                        profit,
                        (equity + old_equity) / 2
                    ),
                [
                    (current, "net_profit"),
                    (current, "total_equity"),
                    (previous, "total_equity")
                ]
            ),

            self.calculate(
                "return_on_assets",
                "Net profit / Average total assets * 100",
                "percent",
                lambda profit, assets, old_assets:
                    self.calculator.return_on_assets(
                        profit,
                        (assets + old_assets) / 2
                    ),
                [
                    (current, "net_profit"),
                    (current, "total_assets"),
                    (previous, "total_assets")
                ]
            ),

            self.calculate(
                "debt_to_equity",
                "(Current borrowings + Non-current "
                "borrowings) / Total equity",
                "ratio",
                lambda current_debt, long_debt, equity:
                    self.calculator.debt_to_equity(
                        current_debt + long_debt,
                        equity
                    ),
                [
                    (current, "current_borrowings"),
                    (current, "non_current_borrowings"),
                    (current, "total_equity")
                ]
            ),

            self.calculate(
                "operating_margin",
                "Operating profit / Revenue * 100",
                "percent",
                self.calculator.operating_margin,
                [
                    (current, "operating_profit"),
                    (current, "revenue")
                ]
            ),

            self.calculate(
                "gross_profit_margin",
                "Gross profit / Revenue * 100",
                "percent",
                self.calculator.net_profit_margin,
                [
                    (current, "gross_profit"),
                    (current, "revenue")
                ]
            ),

            self.calculate(
                "free_cash_flow",
                "Operating cash flow - Capital expenditure",
                "crore",
                lambda cash_flow, capex:
                    cash_flow - capex,
                [
                    (current, "operating_cash_flow"),
                    (current, "capital_expenditure")
                ]
            )
        ]

        return ratios

    def get_growth(
        self,
        company,
        financial_year,
        statement_type="consolidated"
    ):

        current = self.get_metrics(
            company=company,
            financial_year=financial_year,
            statement_type=statement_type
        )

        previous = self.get_metrics(
            company=company,
            financial_year=self.previous_year(
                financial_year
            ),
            statement_type=statement_type
        )

        growth_metrics = [
            "revenue",
            "net_profit",
            "total_assets",
            "total_equity",
            "operating_cash_flow"
        ]

        def growth(current_value, previous_value):

            if previous_value <= 0:
                raise ValueError(
                    "Percentage growth requires "
                    "a positive previous-year value"
                )

            return self.calculator.revenue_growth(
                current_value,
                previous_value
            )

        return [

            self.calculate(
                f"{metric}_growth",
                "(Current - Previous) / Previous * 100",
                "percent",
                growth,
                [
                    (current, metric),
                    (previous, metric)
                ]
            )

            for metric in growth_metrics
        ]

    def get_summary(
        self,
        company,
        financial_year,
        statement_type="consolidated"
    ):

        return CompanyFinancialSummary(
            company=company,
            financial_year=financial_year,
            statement_type=statement_type,
            metrics=self.get_metrics(
                company=company,
                financial_year=financial_year,
                statement_type=statement_type
            ),
            ratios=self.get_ratios(
                company=company,
                financial_year=financial_year,
                statement_type=statement_type
            )
        )

    def get_history(
        self,
        company,
        metric,
        statement_type="consolidated"
    ):

        records = self.get_metrics(
            company=company,
            metric=metric,
            statement_type=statement_type
        )

        return sorted(
            records,
            key=lambda record: record.financial_year
        )

    def compare_companies(
        self,
        request: FinancialComparisonRequest
    ):

        summaries = []
        warnings = []

        if len(set(request.companies)) != len(
            request.companies
        ):
            raise ValueError("Duplicate companies")

        for company in request.companies:

            summary = self.get_summary(
                company=company,
                financial_year=request.financial_year,
                statement_type=request.statement_type
            )

            selected = []

            for metric in dict.fromkeys(request.metrics):

                try:

                    unit = (
                        "per_share"
                        if metric in ("eps", "diluted_eps")
                        else "crore"
                    )

                    record = self.select_metric(
                        summary.metrics,
                        metric,
                        unit
                    )

                    selected.append(record)

                except ValueError as error:

                    warnings.append(
                        f"{company}: {error}"
                    )

            summary.metrics = selected

            summaries.append(summary)

        return FinancialComparisonResponse(
            financial_year=request.financial_year,
            statement_type=request.statement_type,
            companies=summaries,
            warnings=warnings
        )

    def get_health(self):

        verified = self.repository.get_metrics(
            verified_only=True
        )

        all_records = self.repository.get_metrics(
            verified_only=False
        )

        return {
            "status": "healthy" if verified else "empty",
            "companies": len({
                record["company"]
                for record in verified
            }),
            "total_records": len(all_records),
            "verified_records": len(verified),
            "unverified_records": (
                len(all_records) - len(verified)
            ),
            "unique_metrics": len({
                record["metric"]
                for record in verified
            })
        }


financial_service = FinancialService()
