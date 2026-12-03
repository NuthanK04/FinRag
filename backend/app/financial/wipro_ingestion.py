from decimal import Decimal

from sqlalchemy.dialects.postgresql import insert

from app.database.connection import SessionLocal
from app.database.financial_model import FinancialMetric


SOURCE = "Wipro-Annual-report-2024-2025.pdf"

# Original reported values in INR million.
# EPS values are INR per share.

METRICS = [
    ("revenue", "890884", "897603", 272,
     "Revenue from operations", "crore"),

    ("net_profit", "132180", "111121", 272,
     "Profit for the year", "crore"),

    ("profit_attributable_to_owners", "131354", "110452", 273,
     "Profit attributable to equity holders", "crore"),

    ("profit_before_tax", "174957", "147210", 272,
     "Profit before tax", "crore"),

    ("total_assets", "1281852", "1147906", 270,
     "Total assets", "crore"),

    ("current_assets", "777775", "650662", 270,
     "Total current assets", "crore"),

    ("non_current_assets", "504077", "497244", 270,
     "Total non-current assets", "crore"),

    ("total_equity", "825779", "746670", 270,
     "Total equity", "crore"),

    ("equity_attributable_to_owners", "823641", "745330", 270,
     "Equity attributable to equity holders", "crore"),

    ("total_liabilities", "456073", "401236", 271,
     "Total liabilities", "crore"),

    ("current_liabilities", "286253", "252458", 271,
     "Total current liabilities", "crore"),

    ("non_current_liabilities", "169820", "148778", 271,
     "Total non-current liabilities", "crore"),

    ("cash_and_equivalents", "121974", "96953", 270,
     "Cash and cash equivalents", "crore"),

    ("current_borrowings", "97863", "79166", 271,
     "Current borrowings", "crore"),

    ("non_current_borrowings", "63954", "62300", 271,
     "Non-current borrowings", "crore"),

    ("operating_cash_flow", "169426", "176216", 276,
     "Net cash generated from operating activities", "crore"),

    ("investing_cash_flow", "-80730", "11680", 276,
     "Net cash generated from or used in investing activities",
     "crore"),

    ("eps", "12.56", "10.44", 273,
     "Basic earnings per equity share", "per_share"),

    ("diluted_eps", "12.52", "10.41", 273,
     "Diluted earnings per equity share", "per_share")
]


def normalize_value(raw_value, unit):

    value = Decimal(raw_value)

    if unit == "crore":
        return value / Decimal("10")

    if unit == "per_share":
        return value

    raise ValueError(f"Unsupported unit: {unit}")


def ingest_wipro():

    count = 0

    with SessionLocal.begin() as db:

        for metric, current, previous, page, label, unit in METRICS:

            periods = [
                ("2024-25", current, 2025),
                ("2023-24", previous, 2024)
            ]

            for financial_year, raw_value, year in periods:

                value = normalize_value(raw_value, unit)

                original_unit = (
                    "million" if unit == "crore"
                    else "per_share"
                )

                evidence = (
                    f"Wipro Integrated Annual Report 2024-25; "
                    f"Consolidated financial statements under Ind AS; "
                    f"Printed page {page + 14}; "
                    f"PDF page {page}; "
                    f"March 31, {year}; "
                    f"{label}; "
                    f"Original value: {raw_value} INR {original_unit}; "
                    f"Normalized value: {value} INR {unit}; "
                    f"Reviewed against statement image."
                )

                record = {
                    "company": "Wipro",
                    "financial_year": financial_year,
                    "metric": metric,
                    "statement_type": "consolidated",
                    "value": value,
                    "currency": "INR",
                    "unit": unit,
                    "source": SOURCE,
                    "page": page,
                    "evidence": evidence,
                    "verified": True
                }

                statement = insert(
                    FinancialMetric
                ).values(**record)

                statement = statement.on_conflict_do_update(
                    constraint="uq_financial_metric_source",
                    set_={
                        "verified": True,
                        "evidence": evidence
                    },
                    where=(
                        (FinancialMetric.value == value)
                        & (FinancialMetric.unit == unit)
                        & (FinancialMetric.currency == "INR")
                    )
                ).returning(FinancialMetric.id)

                record_id = db.execute(
                    statement
                ).scalar_one_or_none()

                if record_id is None:
                    raise ValueError(
                        f"Conflicting value or unit: "
                        f"{metric} {financial_year}"
                    )

                count += 1

                print(
                    f"VERIFIED | Wipro | {financial_year} | "
                    f"{metric} | {value} {unit}"
                )

    print("\n" + "=" * 60)
    print("WIPRO VERIFIED INGESTION COMPLETED")
    print("Records processed:", count)
    print("=" * 60)


if __name__ == "__main__":
    ingest_wipro()
