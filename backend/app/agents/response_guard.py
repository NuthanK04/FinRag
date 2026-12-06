from app.agents.evidence_fallback import evidence_fallback
from time import perf_counter

from app.agents.response_agent import response_agent
from app.agents.response_validator import response_validator
from app.agents.response_formatter import response_formatter
from app.agents.evidence_mapper import evidence_mapper


class ResponseGuard:

    MAX_RETRIES = 1

    async def run(self, state):

        start = perf_counter()
        warnings = []
        errors = []
        retries = 0

        def finish(answer, status, valid):

            return {
                "answer": answer,
                "status": status,
                "warnings": warnings,
                "errors": errors,
                "completed_agents": ["response_guard"],
                "execution_trace": [{
                    "agent": "response_guard",
                    "status": status,
                    "response_valid": valid,
                    "retries": retries,
                    "duration_ms": round(
                        (perf_counter() - start) * 1000, 2
                    )
                }]
            }

        if not state.get("validation_passed"):

            return finish(
                "Unable to generate a verified answer.",
                "validation_failed",
                False
            )

        validation = response_validator.validate(state)

        if validation["valid"]:

            return finish(
                state["answer"],
                state.get("status", "generated"),
                True
            )

        financial = response_formatter.format(state)
        evidence = evidence_mapper.build(state)

        financial_section = (
            "## Financial Results\n\n" + financial
            if financial else ""
        )

        for attempt in range(self.MAX_RETRIES):

            if not evidence["context"]:
                break

            retries += 1

            correction = (
                state["question"]
                + "\n\nCORRECTION REQUIREMENTS:\n"
                + "Generate only concise qualitative findings.\n"
                + "Use one bullet per finding.\n"
                + "Every bullet must end with a valid citation.\n"
                + "Do not use headings or uncited conclusions.\n"
                + "Do not invent facts or citation IDs.\n"
                + "Allowed citation IDs: "
                + ", ".join(evidence["citation_ids"])
                + "\nPrevious validation errors:\n"
                + "\n".join(validation["errors"])
            )

            try:

                analysis = await response_agent.generate_analysis(
                    correction,
                    evidence["context"],
                    evidence["evidence_map"]
                )

                if not analysis.strip():
                    continue

                sections = []

                if financial_section:
                    sections.append(financial_section)

                sections.append(
                    "## Research and Risk Analysis\n\n"
                    + analysis
                )

                candidate = "\n\n".join(sections)

                validation = response_validator.validate({
                    **state,
                    "answer": candidate
                })

                if validation["valid"]:

                    warnings.append(
                        "Qualitative response regenerated "
                        "after citation validation failure."
                    )

                    all_warnings = list(dict.fromkeys(
                        state.get("warnings", []) + warnings
                    ))

                    candidate += (
                        "\n\n## Limitations\n\n"
                        + "\n".join(
                            f"- {w}" for w in all_warnings
                        )
                    )

                    return finish(candidate, "partial", True)

            except Exception as exc:

                warnings.append(
                    f"Response regeneration failed: "
                    f"{type(exc).__name__}"
                )

        fallback = evidence_fallback.generate(state)

        if fallback:
            sections = [financial_section] if financial_section else []
            sections.append("## Research and Risk Analysis\n\n" + fallback)
            candidate = "\n\n".join(sections)
            check = response_validator.validate({**state, "answer": candidate})
            if check["valid"]:
                warnings.append("LLM synthesis unavailable. Showing retrieved evidence excerpts instead.")
                all_warnings = list(dict.fromkeys(state.get("warnings", []) + warnings))
                candidate += "\n\n## Limitations\n\n" + "\n".join("- " + w for w in all_warnings)
                return finish(candidate, "partial", True)

        warnings.append(
            "Qualitative analysis omitted because "
            "response validation failed."
        )

        if financial_section:

            all_warnings = list(dict.fromkeys(
                state.get("warnings", []) + warnings
            ))

            answer = (
                financial_section
                + "\n\n## Limitations\n\n"
                + "\n".join(
                    f"- {w}" for w in all_warnings
                )
            )

            final_check = response_validator.validate({
                **state,
                "answer": answer,
                "selected_agents": ["financial"]
            })

            if final_check["valid"]:
                return finish(answer, "partial", True)

        return finish(
            "Unable to provide a sufficiently verified answer. "
            "Please refine the question or provide additional evidence.",
            "response_validation_failed",
            False
        )


response_guard = ResponseGuard()
