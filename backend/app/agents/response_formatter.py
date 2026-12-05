from decimal import Decimal


class ResponseFormatter:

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

    @staticmethod
    def format_value(value, unit):

        number = Decimal(str(value))
        formatted = f"{number:,.2f}".rstrip("0").rstrip(".")

        if unit == "crore":
            return f"₹{formatted} crore"

        if unit == "per_share":
            return f"₹{formatted} per share"

        if unit == "percent":
            return f"{formatted}%"

        if unit == "ratio":
            return f"{formatted}x"

        return f"{formatted} {unit}"

    def format(self, state):

        if not state.get("validation_passed"):
            raise ValueError("Financial output is not validated")

        citations = {
            self.source_key(source): source["source_id"]
            for source in state.get("sources", [])
            if source.get("source_id", "").startswith("F")
        }

        lines = []

        for result in state.get("financial_results", []):

            company = result["company"]
            year = result["financial_year"]
            statement = result["statement_type"]

            lines.append(
                f"### {company} — FY {year}"
            )

            lines.append(
                f"Statement type: {statement.title()}"
            )

            for metric in result.get("metrics", []):

                name = metric["metric"].replace("_", " ").title()

                value = self.format_value(
                    metric["value"],
                    metric["unit"]
                )

                citation = citations[self.source_key(metric)]

                lines.append(
                    f"- **{name}:** {value} [{citation}]"
                )

            calculations = (
                result.get("ratios", [])
                + result.get("growth", [])
            )

            for item in calculations:

                name = item["name"].replace("_", " ").title()

                if item["status"] == "unavailable":
                    lines.append(
                        f"- **{name}:** Unavailable — {item['reason']}"
                    )
                    continue

                value = self.format_value(
                    item["value"],
                    item["unit"]
                )

                ids = list(dict.fromkeys(
                    citations[self.source_key(source)]
                    for source in item.get("sources", [])
                ))

                refs = " ".join(f"[{sid}]" for sid in ids)

                lines.append(
                    f"- **{name}:** {value} {refs}"
                )

                lines.append(
                    f"  - Formula: {item['formula']}"
                )

            lines.append("")

        return "\n".join(lines).strip()


response_formatter = ResponseFormatter()
