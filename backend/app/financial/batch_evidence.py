import json
from pathlib import Path

from app.financial.evidence_extractor import evidence_extractor
from app.rag.document_registry import DOCUMENTS, DATASET_PATH


OUTPUT_DIR = (
    Path(__file__).resolve().parents[3]
    / "datasets"
    / "processed"
    / "financial_data"
)


def generate_evidence():

    for document in DOCUMENTS:

        company = document["company"]

        if company == "Infosys":
            continue

        source = DATASET_PATH / document["filename"]

        output = OUTPUT_DIR / company
        output.mkdir(parents=True, exist_ok=True)

        print("\n" + "=" * 60)
        print("Company:", company)
        print("Financial year:", document["financial_year"])
        print("Source:", source.name)

        import pymupdf

        candidates = []

        with pymupdf.open(source) as pdf:

            for index, page in enumerate(pdf):

                text = " ".join(
                    page.get_text().lower().split()
                )

                headings = [
                    "consolidated balance sheet",
                    "consolidated statement of financial position",
                    "consolidated statement of profit and loss",
                    "consolidated statement of profit or loss",
                    "consolidated income statement",
                    "consolidated statement of cash flows",
                    "consolidated cash flow statement"
                ]

                financial_terms = [
                    "total assets",
                    "total equity",
                    "current liabilities",
                    "revenue from operations",
                    "profit for the year",
                    "earnings per share",
                    "operating activities",
                    "financing activities",
                    "investing activities"
                ]

                heading_matches = [
                    h for h in headings if h in text
                ]

                term_matches = [
                    t for t in financial_terms if t in text
                ]

                if heading_matches and len(term_matches) >= 2:

                    candidates.append({
                        "page": index + 1,
                        "headings": heading_matches,
                        "financial_terms": term_matches
                    })

        for candidate in candidates:

            page = candidate["page"]

            evidence = evidence_extractor.extract(
                source, page
            )

            with (output / f"page-{page}.json").open(
                "w", encoding="utf-8"
            ) as file:

                json.dump(
                    evidence,
                    file,
                    indent=2,
                    ensure_ascii=False
                )

            evidence_extractor.render_page(
                source,
                page,
                output / f"page-{page}.png"
            )

            print(f"Page {page}: Evidence saved")

        with (output / "manifest.json").open(
            "w", encoding="utf-8"
        ) as file:

            json.dump(candidates, file, indent=2)

        print("Candidate pages:", len(candidates))

    print("\nMULTI-COMPANY EVIDENCE EXTRACTION COMPLETED")


if __name__ == "__main__":
    generate_evidence()
