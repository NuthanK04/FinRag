from time import perf_counter

from app.agents.state import AgentState
from app.agents.citation_validator import citation_validator
from app.agents.evidence_validator import evidence_validator
from app.agents.financial_output_validator import financial_output_validator


class ValidationAgent:

    def run(self, state: AgentState):

        start = perf_counter()
        errors, warnings = [], []
        results = {}

        validators = {
            "citations": lambda: citation_validator.validate(
                state.get("sources", [])
            ),
            "evidence": lambda: evidence_validator.validate(state),
            "financial": lambda: financial_output_validator.validate(state)
        }

        for name, validator in validators.items():

            try:
                result = validator()
                results[name] = result

                errors.extend(result.get("errors", []))
                warnings.extend(result.get("warnings", []))

                if not result.get("valid"):
                    errors.append(f"{name} validation failed")

            except Exception as exc:
                errors.append(f"{name}: {type(exc).__name__}: {exc}")
                results[name] = {"valid": False}

        selected = set(state.get("selected_agents", []))
        completed = set(state.get("completed_agents", []))

        missing = selected - completed

        if missing:
            errors.append(
                f"Agents not completed: {sorted(missing)}"
            )

        if state.get("errors"):
            errors.append("Upstream agent execution errors detected")

        financial_data = any(
            item.get("metrics") or any(
                calc.get("status") == "available"
                for calc in item.get("ratios", []) + item.get("growth", [])
            )
            for item in state.get("financial_results", [])
        )

        has_evidence = bool(
            financial_data
            or state.get("research_results")
            or state.get("risk_results")
        )

        if not has_evidence:
            errors.append("No usable evidence available")

        if not state.get("sources"):
            errors.append("No supporting citations available")

        passed = not errors

        status = (
            "failed" if not passed
            else "partial" if warnings or state.get("warnings")
            else "completed"
        )

        return {
            "validation_results": results,
            "validation_passed": passed,
            "warnings": warnings,
            "errors": errors,
            "completed_agents": ["validation"],
            "status": (
                "validated" if passed else "validation_failed"
            ),
            "execution_trace": [{
                "agent": "validation",
                "status": status,
                "validation_passed": passed,
                "validators_executed": len(results),
                "error_count": len(errors),
                "warning_count": len(warnings),
                "duration_ms": round(
                    (perf_counter() - start) * 1000, 2
                )
            }]
        }


validation_agent = ValidationAgent()
