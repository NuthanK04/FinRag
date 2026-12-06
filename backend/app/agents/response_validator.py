import re

from app.agents.response_formatter import response_formatter
from app.agents.context_builder import context_builder


class ResponseValidator:

    CITATION_PATTERN = re.compile(r"\[([FRK]\d+)\]")

    def validate(self, state):

        errors, warnings = [], []

        answer = state.get("answer", "").strip()

        citations = self.CITATION_PATTERN.findall(answer)

        known_ids = {
            source["source_id"]
            for source in state.get("sources", [])
            if source.get("source_id")
        }

        def finish():
            return {
                "valid": not errors,
                "citation_count": len(citations),
                "unique_citations": len(set(citations)),
                "errors": errors,
                "warnings": warnings
            }

        if not state.get("validation_passed"):
            errors.append("Input evidence failed validation")
            return finish()

        if not answer:
            errors.append("Empty response")
            return finish()

        unknown = set(citations) - known_ids

        if unknown:
            errors.append(
                f"Unknown citations: {sorted(unknown)}"
            )

        try:
            expected = response_formatter.format(state)

            if expected:
                expected_section = (
                    "## Financial Results\n\n" + expected
                )

                actual_section = answer.split(
                    "\n\n## Research and Risk Analysis", 1
                )[0].split(
                    "\n\n## Limitations", 1
                )[0].strip()

                if actual_section != expected_section:
                    errors.append(
                        "Verified financial section was modified"
                    )

        except Exception as exc:
            errors.append(
                f"Financial verification failed: {exc}"
            )

        heading = "## Research and Risk Analysis"

        if heading in answer:

            analysis = answer.split(heading, 1)[1]

            analysis = analysis.split(
                "\n\n## Limitations", 1
            )[0].strip()

            evidence = context_builder.build(state)

            allowed = set(evidence["citation_ids"])

            analysis_ids = set(
                self.CITATION_PATTERN.findall(analysis)
            )

            if not analysis_ids:
                errors.append(
                    "Qualitative analysis has no citations"
                )

            invalid = analysis_ids - allowed

            if invalid:
                errors.append(
                    f"Unsupported qualitative citations: "
                    f"{sorted(invalid)}"
                )

            paragraphs = [
                paragraph.strip()
                for paragraph in re.split(r"\n\s*\n", analysis)
                if paragraph.strip()
            ]

            for paragraph in paragraphs:

                lines = [
                    line for line in paragraph.splitlines()
                    if line.strip()
                    and not line.strip().startswith("#")
                ]

                for line in lines:

                    if not self.CITATION_PATTERN.search(line):
                        errors.append(
                            "Uncited qualitative content: "
                            + line[:100]
                        )

        elif set(state.get("selected_agents", [])) & {
            "research", "risk"
        }:
            evidence = context_builder.build(state)

            if evidence["context"]:
                errors.append(
                    "Qualitative analysis missing despite available evidence"
                )
            else:
                warnings.append(
                    "Qualitative analysis is unavailable"
                )

        errors[:] = list(dict.fromkeys(errors))

        return finish()


response_validator = ResponseValidator()
