class ContextBuilder:

    MAX_CONTEXT_CHARS = 18000

    def build(self, state):

        if not state.get("validation_passed"):
            raise ValueError("Evidence is not validated")

        evidence = {}
        warnings = []

        for category, results in [
            ("research", state.get("research_results", [])),
            ("risk", state.get("risk_results", []))
        ]:

            for item in results:

                text = " ".join(item["text"].split())

                key = (
                    item["source"],
                    item["page"],
                    item.get("chunk_id") or text
                )

                if key not in evidence:
                    evidence[key] = {
                        "source_ids": [],
                        "categories": [],
                        "company": item["company"],
                        "financial_year": item["financial_year"],
                        "source": item["source"],
                        "page": item["page"],
                        "text": text
                    }

                entry = evidence[key]

                if item["source_id"] not in entry["source_ids"]:
                    entry["source_ids"].append(item["source_id"])

                if category not in entry["categories"]:
                    entry["categories"].append(category)

        blocks = []
        included_ids = []
        total_chars = 0

        for entry in evidence.values():

            refs = " ".join(
                f"[{sid}]" for sid in entry["source_ids"]
            )

            block = (
                f"{refs}\n"
                f"Company: {entry['company']}\n"
                f"Report year: {entry['financial_year']}\n"
                f"PDF page: {entry['page']}\n"
                f"Category: {', '.join(entry['categories'])}\n"
                f"Evidence: {entry['text']}"
            )

            if total_chars + len(block) + 2 > self.MAX_CONTEXT_CHARS:
                warnings.append(
                    "Some evidence omitted due to context limit."
                )
                continue

            blocks.append(block)
            included_ids.extend(entry["source_ids"])
            total_chars += len(block) + 2

        return {
            "context": "\n\n".join(blocks),
            "original_count": (
                len(state.get("research_results", []))
                + len(state.get("risk_results", []))
            ),
            "unique_count": len(evidence),
            "included_count": len(blocks),
            "citation_ids": included_ids,
            "context_chars": len("\n\n".join(blocks)),
            "warnings": list(dict.fromkeys(warnings))
        }


context_builder = ContextBuilder()
