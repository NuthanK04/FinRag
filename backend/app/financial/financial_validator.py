import re

from app.rag.document_registry import (
    DOCUMENTS,
    DATASET_PATH
)

import pymupdf


class FinancialValidator:

    NON_NEGATIVE_METRICS = {
        "revenue",
        "total_assets",
        "current_assets",
        "current_liabilities",
        "total_debt",
        "cash_and_equivalents"
    }

    def validate(self, record):

        errors = []

        if not record.value.is_finite():
            errors.append("Invalid numerical value")

        elif (
            record.metric in self.NON_NEGATIVE_METRICS
            and record.value < 0
        ):
            errors.append(
                "Metric cannot have a negative value"
            )

        if not re.fullmatch(
            r"20\d{2}-\d{2}",
            record.financial_year
        ):
            errors.append("Invalid financial year")

        else:

            start, end = record.financial_year.split("-")

            if (int(start) + 1) % 100 != int(end):
                errors.append("Invalid financial year range")

        if record.currency != "INR":
            errors.append("Unsupported currency")

        if record.unit not in {
            "crore", "million", "rupees", "rupees_per_share"
        }:
            errors.append("Unsupported financial unit")

        document = next(
            (
                doc for doc in DOCUMENTS
                if doc["company"] == record.company
                and doc["filename"] == record.source
            ),
            None
        )

        if document is None:

            errors.append("Unknown source document")

        else:

            path = DATASET_PATH / document["filename"]

            if not path.is_file():

                errors.append("Source PDF missing")

            else:

                with pymupdf.open(path) as pdf:

                    if not 1 <= record.page <= len(pdf):

                        errors.append("Invalid source page")

        if not record.evidence.strip():
            errors.append("Missing source evidence")

        return {
            "valid": not errors,
            "errors": errors,
            "source_verified": False
        }


financial_validator = FinancialValidator()
