class EvidenceValidator:

    def validate(self, state):
        errors, warnings = [], []
        seen = set()
        duplicates = 0

        sources = {
            s.get("source_id"): s
            for s in state.get("sources", [])
        }

        companies = set(state.get("companies", []))
        years = set(state.get("financial_years", []))

        results = (
            state.get("research_results", [])
            + state.get("risk_results", [])
        )

        for item in results:
            sid = item.get("source_id")

            if not item.get("text", "").strip():
                errors.append(f"{sid}: Empty evidence")

            if not sid or sid not in sources:
                errors.append(f"{sid}: Missing citation")
            else:
                for field in (
                    "company", "financial_year",
                    "source", "page", "chunk_id"
                ):
                    if item.get(field) != sources[sid].get(field):
                        errors.append(
                            f"{sid}: Citation mismatch: {field}"
                        )

            if companies and item.get("company") not in companies:
                errors.append(f"{sid}: Unexpected company")

            if years and item.get("financial_year") not in years:
                errors.append(f"{sid}: Unexpected report year")

            key = (
                item.get("source"),
                item.get("page"),
                item.get("chunk_id") or item.get("text")
            )

            if key in seen:
                duplicates += 1

            seen.add(key)

        if duplicates:
            warnings.append(
                f"{duplicates} duplicate evidence passages detected."
            )

        return {
            "valid": not errors,
            "evidence_count": len(results),
            "unique_evidence": len(seen),
            "duplicate_count": duplicates,
            "errors": errors,
            "warnings": warnings
        }


evidence_validator = EvidenceValidator()
