from pathlib import Path
import json
import pdfplumber


class FinancialTableExtractor:

    KEYWORDS = [
        "consolidated balance sheet",
        "consolidated statement of profit",
        "consolidated statement of income",
        "consolidated statement of cash",
        "standalone balance sheet",
        "standalone statement of profit",
        "standalone statement of cash",
        "revenue from operations",
        "total assets",
        "profit for the year"
    ]

    def extract_tables(
        self,
        file_path,
        company,
        financial_year
    ):

        path = Path(file_path)

        if not path.is_file():
            raise FileNotFoundError(path)

        results = []

        with pdfplumber.open(path) as pdf:

            total_pages = len(pdf.pages)

            print("Company:", company)
            print("Total pages:", total_pages)

            for page_number, page in enumerate(
                pdf.pages,
                start=1
            ):

                text = page.extract_text() or ""

                normalized = " ".join(
                    text.lower().split()
                )

                matched_keywords = [
                    keyword
                    for keyword in self.KEYWORDS
                    if keyword in normalized
                ]

                if not matched_keywords:
                    continue

                tables = page.extract_tables()

                for index, table in enumerate(
                    tables,
                    start=1
                ):

                    if not table or len(table) < 3:
                        continue

                    cleaned_rows = []

                    for row in table:

                        cleaned_row = [
                            str(cell).strip()
                            if cell is not None
                            else ""
                            for cell in row
                        ]

                        if any(cleaned_row):
                            cleaned_rows.append(
                                cleaned_row
                            )

                    if len(cleaned_rows) < 3:
                        continue

                    results.append({
                        "company": company,
                        "financial_year": financial_year,
                        "source": path.name,
                        "page": page_number,
                        "table_id": (
                            f"{company}_{financial_year}_"
                            f"{page_number}_{index}"
                        ),
                        "matched_keywords": matched_keywords,
                        "rows": cleaned_rows
                    })

                print(
                    f"Page {page_number}/{total_pages} "
                    f"| Tables collected: {len(results)}",
                    flush=True
                )

        return results

    def save_tables(self, tables, output_path):

        path = Path(output_path)

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with path.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                tables,
                file,
                indent=2,
                ensure_ascii=False
            )

        print("Tables saved:", path)


table_extractor = FinancialTableExtractor()
