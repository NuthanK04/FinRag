from decimal import Decimal

from sqlalchemy.dialects.postgresql import insert

from app.database.connection import SessionLocal
from app.database.financial_model import FinancialMetric


SOURCE = "HCL-Annual-Report-2025-2026.pdf"

METRICS = [
    ("revenue", "130144", "117055", 375,
     "Revenue from operations", "crore"),

    ("net_profit", "16652", "17399", 375,
     "Profit for the year", "crore"),

    ("profit_attributable_to_owners", "16642", "17390", 376,
     "Profit attributable to owners", "crore"),

    ("profit_before_tax", "22102", "23261", 375,
     "Profit before tax", "crore"),

    ("total_assets", "116258", "105544", 373,
     "Total assets", "crore"),

    ("current_assets", "70542", "62109", 373,
     "Total current assets", "crore"),

    ("non_current_assets", "45716", "43435", 373,
     "Total non-current assets", "crore"),

    ("total_equity", "75197", "69673", 373,
     "Total equity", "crore"),

    ("equity_attributable_to_owners", "75165", "69655", 373,
     "Equity attributable to owners", "crore"),

    ("total_liabilities", "41061", "35871", 374,
     "Total liabilities", "crore"),

    ("current_liabilities", "31826", "28039", 374,
     "Total current liabilities", "crore"),

    ("non_current_liabilities", "9235", "7832", 374,
     "Total non-current liabilities", "crore"),

    ("cash_and_equivalents", "8265", "8245", 373,
     "Balance sheet cash and cash equivalents", "crore"),

    ("current_borrowings", "122", "2221", 374,
     "Current borrowings", "crore"),

    ("non_current_borrowings", "37", "70", 374,
     "Non-current borrowings", "crore"),

    ("operating_cash_flow", "19975", "22261", 379,
     "Net cash flow from operating activities", "crore"),

    ("investing_cash_flow", "-1473", "-4914", 379,
     "Net cash flow used in investing activities", "crore"),

    ("financing_cash_flow", "-19369", "-18561", 379,
     "Net cash flow used in financing activities", "crore"),

    ("eps", "61.46", "64.16", 376,
     "Basic earnings per share", "per_share"),

    ("diluted_eps", "61.36", "64.09", 376,
     "Diluted earnings per share", "per_share")
]


def ingest_hcltech():

    count = 0

    with SessionLocal.begin() as db:

        for metric, current, previous, page, label, unit in METRICS:

            periods = [
                ("2025-26", current, 2026),
                ("2024-25", previous, 2025)
            ]

            for financial_year, raw_value, year in periods:

                value = Decimal(raw_value)

                evidence = (
                    f"HCLTech Integrated Annual Report 2025-26; "
                    f"Consolidated financial statements; "
                    f"Printed page {page - 3}; "
                    f"PDF page {page}; "
                    f"March 31, {year}; "
                    f"{label}; "
                    f"Original value: {raw_value} INR {unit}; "
                    f"Reviewed against statement image."
                )

                record = {
                    "company": "HCLTech",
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
                    f"VERIFIED | HCLTech | {financial_year} | "
                    f"{metric} | {value} {unit}"
                )

    print("\n" + "=" * 60)
    print("HCLTECH VERIFIED INGESTION COMPLETED")
    print("Records processed:", count)
    print("=" * 60)


if __name__ == "__main__":
    ingest_hcltech()
