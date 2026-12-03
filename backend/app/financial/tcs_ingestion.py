from decimal import Decimal

from sqlalchemy.dialects.postgresql import insert

from app.database.connection import SessionLocal
from app.database.financial_model import FinancialMetric


SOURCE = "TCS-annual-report-2024-2025.pdf"

# metric, FY2025, FY2024, PDF page, source row, unit

METRICS = [
    ("revenue", "255324", "240893", 181,
     "Revenue from operations", "crore"),

    ("net_profit", "48797", "46099", 181,
     "Profit for the year", "crore"),

    ("profit_attributable_to_owners", "48553", "45908", 181,
     "Profit attributable to shareholders", "crore"),

    ("profit_before_tax", "65331", "61997", 181,
     "Profit before tax", "crore"),

    ("total_assets", "159629", "146449", 180,
     "Total assets", "crore"),

    ("current_assets", "123011", "112984", 180,
     "Total current assets", "crore"),

    ("non_current_assets", "36618", "33465", 180,
     "Total non-current assets", "crore"),

    ("total_equity", "95771", "91319", 180,
     "Total equity", "crore"),

    ("equity_attributable_to_owners", "94756", "90489", 180,
     "Equity attributable to shareholders", "crore"),

    ("current_liabilities", "53001", "46104", 180,
     "Total current liabilities", "crore"),

    ("non_current_liabilities", "10857", "9026", 180,
     "Total non-current liabilities", "crore"),

    ("cash_and_equivalents", "8342", "9016", 180,
     "Cash and cash equivalents", "crore"),

    ("operating_cash_flow", "48908", "44338", 184,
     "Net cash flows generated from operating activities",
     "crore"),

    ("investing_cash_flow", "-2318", "6026", 185,
     "Net cash flows from investing activities", "crore"),

    ("financing_cash_flow", "-47438", "-48536", 185,
     "Net cash flows used in financing activities", "crore"),

    ("eps", "134.19", "125.88", 181,
     "Basic earnings per equity share", "per_share"),

    ("diluted_eps", "134.19", "125.88", 181,
     "Diluted earnings per equity share", "per_share")
]


def ingest_tcs():

    count = 0

    with SessionLocal.begin() as db:

        for metric, current, previous, page, label, unit in METRICS:

            periods = [
                ("2024-25", current, 2025),
                ("2023-24", previous, 2024)
            ]

            for financial_year, value, year in periods:

                evidence = (
                    f"TCS Integrated Annual Report 2024-25; "
                    f"Consolidated financial statements; "
                    f"Printed page {page - 2}; "
                    f"PDF page {page}; "
                    f"March 31, {year}; "
                    f"{label}: {value} INR {unit}. "
                    f"Reviewed against statement image."
                )

                record = {
                    "company": "TCS",
                    "financial_year": financial_year,
                    "metric": metric,
                    "statement_type": "consolidated",
                    "value": Decimal(value),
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
                        FinancialMetric.value == Decimal(value)
                    )
                ).returning(FinancialMetric.id)

                record_id = db.execute(
                    statement
                ).scalar_one_or_none()

                if record_id is None:
                    raise ValueError(
                        f"Conflicting value: "
                        f"{metric} {financial_year}"
                    )

                count += 1

                print(
                    f"VERIFIED | TCS | {financial_year} | "
                    f"{metric} | {value}"
                )

    print("\n" + "=" * 60)
    print("TCS VERIFIED INGESTION COMPLETED")
    print("Records processed:", count)
    print("=" * 60)


if __name__ == "__main__":
    ingest_tcs()
