from pathlib import Path

from app.financial.evidence_extractor import evidence_extractor
from app.rag.document_registry import DOCUMENTS, DATASET_PATH


REQUIRED_PAGES = {
    "TCS": [180, 181, 184, 185],
    "Wipro": [270, 271, 272, 273, 274, 275, 276],
    "HCLTech": [373, 374, 375, 376, 379],
    "Tech Mahindra": [554, 555, 556, 557, 558, 559, 560]
}


def render_statements():

    root = Path(
        "../datasets/processed/verification"
    )

    for document in DOCUMENTS:

        company = document["company"]

        if company not in REQUIRED_PAGES:
            continue

        source = DATASET_PATH / document["filename"]

        output = root / company

        output.mkdir(
            parents=True,
            exist_ok=True
        )

        print("\nCompany:", company)

        for page in REQUIRED_PAGES[company]:

            path = evidence_extractor.render_page(
                source,
                page,
                output / f"page-{page}.png"
            )

            print(f"Saved: {path}")

    print("\nALL VERIFICATION IMAGES GENERATED")


if __name__ == "__main__":
    render_statements()
