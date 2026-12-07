import asyncio
import json
import re
import time
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent
API_URL = "http://127.0.0.1:8000/api/v1/agent/ask"


async def evaluate():
    cases = json.loads(
        (ROOT / "advanced_benchmark.json").read_text()
    )

    results = []
    output = ROOT / "results" / "advanced_latest.json"
    output.parent.mkdir(exist_ok=True)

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

                answer = data.get("answer", "")
                sources = data.get("sources", [])
                source_ids = {
                    source.get("source_id") for source in sources
                }

                cited_ids = set(
                    re.findall(r"\[([FRK]\d+)\]", answer)
                )

                if case["category"] == "missing_data":
                    financial_records = data.get(
                        "financial_results", []
                    )

                    no_requested_data = not any(
                        item.get("financial_year") == case["financial_year"]
                        and item.get("metrics")
                        for item in financial_records
                    )

                    passed = (
                        no_requested_data
                        and not sources
                        and data.get("validation_passed") is False
                    )

                    checks = {
                        "no_requested_data": no_requested_data,
                        "no_sources": not sources,
                        "validation_rejected": data.get("validation_passed") is False,
                    }

                else:
                    checks = {
                        "answer_present": bool(answer.strip()),
                        "correct_routing": case["expected_agent"] in data.get("completed_agents", []),
                        "validation_passed": data.get("validation_passed") is True,
                        "response_valid": data.get("response_valid") is True,
                        "citations_present": bool(cited_ids),
                        "citation_ids_valid": cited_ids.issubset(source_ids),
                        "source_metadata_valid": bool(sources) and all(
                            source.get("company") == case["company"]
                            and source.get("financial_year") == case["financial_year"]
                            and source.get("page", 0) > 0
                            for source in sources
                        ),
                    }

                    passed = all(checks.values())

                result = {
                    "id": case["id"],
                    "category": case["category"],
                    "question": case["question"],
                    "passed": passed,
                    "checks": checks,
                    "answer": answer,
                    "sources": sources,
                    "status": data.get("status"),
                    "warnings": data.get("warnings", []),
                    "manual_review_required": True,
                }

            except Exception as error:
                result = {
                    "id": case["id"],
                    "category": case["category"],
                    "question": case["question"],
                    "passed": False,
                    "error": str(error),
                }

            result["duration_seconds"] = round(
                time.perf_counter() - started, 3
            )

            results.append(result)

            total = len(results)
            passed_count = sum(item["passed"] for item in results)

            summary = {
                "total_questions": len(cases),
                "completed": total,
                "passed": passed_count,
                "failed": total - passed_count,
                "automated_check_pass_rate": round(
                    passed_count / total * 100, 2
                ),
                "average_latency_seconds": round(
                    sum(item["duration_seconds"] for item in results)
                    / total, 3
                ),
            }

            output.write_text(json.dumps({
                "summary": summary,
                "results": results,
            }, indent=2))

            status = "PASS" if result["passed"] else "FAIL"
            print(
                result["id"],
                status,
                result["duration_seconds"],
                "seconds",
                flush=True,
            )

    print(json.dumps(summary, indent=2))
    print("REPORT SAVED:", output)


if __name__ == "__main__":
    asyncio.run(evaluate())
