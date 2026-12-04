from collections import Counter


class CitationValidator:

    def validate(self, sources):
        errors = []
        warnings = []

        ids = [
            source.get("source_id")
            for source in sources
            if source.get("source_id")
        ]

        duplicates = [
            key for key, count in Counter(ids).items()
            if count > 1
        ]

        if duplicates:
            errors.append(
                f"Duplicate citation IDs: {duplicates}"
            )

        for source in sources:
            source_id = source.get("source_id", "unknown")

            for field in [
                "source_id", "company",
                "financial_year", "source", "page"
            ]:
                if not source.get(field):
                    errors.append(
                        f"{source_id}: Missing {field}"
                    )

            page = source.get("page")

            if type(page) is not int or page < 1:
                errors.append(
                    f"{source_id}: Invalid PDF page"
                )

        if not sources:
            warnings.append("No citation sources available.")

        return {
            "valid": not errors,
            "source_count": len(sources),
            "unique_citations": len(set(ids)),
            "errors": errors,
            "warnings": warnings
        }


citation_validator = CitationValidator()
