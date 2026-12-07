import asyncio
import json
import math
import time
from datetime import datetime, timezone
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent
API_URL = "http://127.0.0.1:8000/api/v1/agent/ask"


def check_value(data, case):
    for result in data.get("financial_results", []):
        if result.get("company") != case["company"]:
            continue

        if result.get("financial_year") != case["financial_year"]:
            continue

        if result.get("statement_type") != "consolidated":
            continue

        records = result.get("metrics", []) + result.get("ratios", [])

        for record in records:
            name = record.get("metric") or record.get("name")

            if name != case["metric"]:
                continue

            expected_unit = "percent" if name == "net_profit_margin" else "crore"

            if record.get("unit") != expected_unit:
                continue

            if expected_unit == "crore" and record.get("currency") != "INR":
                continue

            try:
                actual = float(record["value"])
                return math.isclose(
                    actual,
                    case["expected_value"],
                    rel_tol=0,
                    abs_tol=0.011,
                ), actual
            except (ValueError, TypeError, KeyError):
                continue

    return False, None


async def evaluate():
    cases = json.loads((ROOT / "benchmark.json").read_text())
    results = []

    async with httpx.AsyncClient(timeout=950) as client:
        for case in cases:
            started = time.perf_counter()

            try:
                response = await client.post(
                    API_URL,
                    json={"question": case["question"]},
                )
                response.raise_for_status()
                data = response.json()

                value_correct, actual = check_value(data, case)

                routing_correct = (
                    case["expected_agent"] in data.get("selected_agents", [])
                    and case["expected_agent"] in data.get("completed_agents", [])
                )

                validation_passed = (
                    data.get("validation_passed") is True
                    and data.get("response_valid") is True
                )

                sources = data.get("sources", [])

                citations_valid = bool(sources) and all(
                    source.get("source_id")
                    and source.get("source")
                    and isinstance(source.get("page"), int)
                    and source["page"] > 0
                    for source in sources
                )

                passed = all([
                    value_correct,
                    routing_correct,
                    validation_passed,
                    citations_valid,
                ])

                result = {
                    "id": case["id"],
                    "question": case["question"],
                    "expected_value": case["expected_value"],
                    "actual_value": actual,
                    "value_correct": value_correct,
                    "routing_correct": routing_correct,
                    "validation_passed": validation_passed,
                    "citations_valid": citations_valid,
                    "passed": passed,
                    "duration_seconds": round(time.perf_counter() - started, 3),
                }

            except Exception as error:
                result = {
                    "id": case["id"],
                    "question": case["question"],
                    "passed": False,
                    "error": str(error),
                    "duration_seconds": round(time.perf_counter() - started, 3),
                }

            results.append(result)

            status = "PASS" if result["passed"] else "FAIL"
            print(f"{case["id"]} | {status} | {case["question"]}", flush=True)

    total = len(results)
    passed = sum(item["passed"] for item in results)

    summary = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "total_questions": total,
        "passed": passed,
        "failed": total - passed,
        "pass_rate": round(passed / total * 100, 2) if total else 0,
        "financial_accuracy": round(sum(item.get("value_correct", False) for item in results) / total * 100, 2) if total else 0,
        "routing_accuracy": round(sum(item.get("routing_correct", False) for item in results) / total * 100, 2) if total else 0,
        "citation_structure_rate": round(sum(item.get("citations_valid", False) for item in results) / total * 100, 2) if total else 0,
        "average_latency_seconds": round(sum(item["duration_seconds"] for item in results) / total, 3) if total else 0,
    }

    report = {"summary": summary, "results": results}

    output = ROOT / "results" / "latest.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(report, indent=2))

    print(json.dumps(summary, indent=2))
    print(f"REPORT SAVED: {output}")


if __name__ == "__main__":
    asyncio.run(evaluate())
