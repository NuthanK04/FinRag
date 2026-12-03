from decimal import Decimal

from sqlalchemy.dialects.postgresql import insert

from app.database.connection import SessionLocal
from app.database.financial_model import FinancialMetric


SOURCE = "TechMahindra-annual-report-2025-2026.pdf"
COMPANY = "Tech Mahindra"

# Original monetary values in INR million.
# EPS values are INR per share.

METRICS = [
    ("revenue", "568154", "529883", 555,
     "Revenue from operations", "crore"),

    ("net_profit", "48055", "42530", 555,
     "Profit after tax", "crore"),

    ("profit_attributable_to_owners", "48109", "42515", 555,
     "Profit attributable to owners", "crore"),

    ("profit_before_tax", "65731", "56532", 555,
     "Profit before tax", "crore"),

    ("total_assets", "493694", "444945", 554,
     "Total assets", "crore"),

    ("current_assets", "275747", "236792", 554,
     "Total current assets", "crore"),

    ("non_current_assets", "217947", "208153", 554,
     "Total non-current assets", "crore"),

    ("total_equity", "300770", "277917", 554,
     "Total equity", "crore"),

    ("current_liabilities", "144975", "126740", 554,
     "Total current liabilities", "crore"),

    ("non_current_liabilities", "35645", "27984", 554,
     "Total non-current liabilities", "crore"),

    ("suspense_account", "12304", "12304", 554,
     "Suspense account net", "crore"),

    ("cash_and_equivalents", "50461", "43185", 554,
     "Cash and cash equivalents", "crore"),

    ("operating_cash_flow", "61720", "57857", 556,
     "Net cash from operating activities", "crore"),

    ("investing_cash_flow", "-4092", "-232", 556,
     "Net cash from investing activities", "crore"),

    ("financing_cash_flow", "-51305", "-57992", 557,
     "Net cash from financing activities", "crore"),

    ("eps", "54.28", "48.00", 555,
     "Basic earnings per share", "per_share"),

    ("diluted_eps", "54.19", "47.91", 555,
     "Diluted earnings per share", "per_share")
]


def normalize_value(raw_value, unit):

    value = Decimal(raw_value)

    if unit == "crore":
        return value / Decimal("10")

    if unit == "per_share":
        return value

    raise ValueError(f"Unsupported unit: {unit}")


def validate_metrics():

    for index, year in [(1, "2025-26"), (2, "2024-25")]:

        values = {
            row[0]: normalize_value(row[index], row[5])
            for row in METRICS
        }

        assert (
            values["current_assets"]
            + values["non_current_assets"]
            == values["total_assets"]
        ), f"Asset reconciliation failed: {year}"

        assert (
            values["total_equity"]
            + values["current_liabilities"]
            + values["non_current_liabilities"]
            + values["suspense_account"]
            == values["total_assets"]
        ), f"Balance sheet reconciliation failed: {year}"

        print(f"ACCOUNTING VALIDATION PASSED | {year}")


def ingest_techmahindra():

    validate_metrics()

    print("\nReview these values against PDF pages 554-557:")

    for metric, current, previous, page, label, unit in METRICS:
        print(
            f"Page {page} | {metric} | "
            f"FY26: {current} | FY25: {previous}"
        )

    confirmation = input(
        "\nHave you confirmed all original values "
        "against the PDF? Type YES to ingest: "
    )

    if confirmation.strip() != "YES":
        print("Ingestion cancelled. No records changed.")
        return

    count = 0

    with SessionLocal.begin() as db:

        for metric, current, previous, page, label, unit in METRICS:

            periods = [
                ("2025-26", current, 2026),
                ("2024-25", previous, 2025)
            ]

            for financial_year, raw_value, year in periods:

                value = normalize_value(raw_value, unit)

                original_unit = (
                    "million" if unit == "crore"
                    else "per_share"
                )

                evidence = (
                    f"Tech Mahindra Integrated Annual Report 2025-26; "
                    f"Consolidated financial statements; "
                    f"Printed page {page - 2}; "
                    f"PDF page {page}; "
                    f"March 31, {year}; "
                    f"{label}; "
                    f"Original value: {raw_value} INR {original_unit}; "
                    f"Normalized value: {value} INR {unit}; "
                    f"Manually confirmed against source."
                )

                record = {
                    "company": COMPANY,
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
                        f"Conflicting value: {metric} "
                        f"{financial_year}"
                    )

                count += 1

                print(
                    f"VERIFIED | {COMPANY} | "
                    f"{financial_year} | {metric} | "
                    f"{value} {unit}"
                )

    print("\n" + "=" * 60)
    print("TECH MAHINDRA VERIFIED INGESTION COMPLETED")
    print("Records processed:", count)
    print("=" * 60)


if __name__ == "__main__":
    ingest_techmahindra()
