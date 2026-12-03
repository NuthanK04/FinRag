import pdfplumber
from pathlib import Path


class AdvancedTableExtractor:

    STRATEGIES = {
        "lines": {
            "vertical_strategy": "lines",
            "horizontal_strategy": "lines"
        },

        "text": {
            "vertical_strategy": "text",
            "horizontal_strategy": "text",
            "min_words_vertical": 2,
            "min_words_horizontal": 1,
            "intersection_tolerance": 5,
            "snap_tolerance": 3,
            "join_tolerance": 3
        },

        "mixed": {
            "vertical_strategy": "text",
            "horizontal_strategy": "lines",
            "intersection_tolerance": 5
        }
    }

    def extract_page(self, file_path, page_number):

        path = Path(file_path)

        results = []

        with pdfplumber.open(path) as pdf:

            page = pdf.pages[page_number - 1]

            for strategy, settings in self.STRATEGIES.items():

                tables = page.extract_tables(
                    table_settings=settings
                )

                for index, table in enumerate(tables, 1):

                    rows = [
                        [
                            str(cell).strip()
                            if cell is not None else ""
                            for cell in row
                        ]
                        for row in table
                    ]

                    rows = [
                        row for row in rows
                        if any(row)
                    ]

                    if len(rows) < 3:
                        continue

                    results.append({
                        "source": path.name,
                        "page": page_number,
                        "strategy": strategy,
                        "table_index": index,
                        "rows": rows
                    })

        return results

    def extract_words(self, file_path, page_number):

        with pdfplumber.open(file_path) as pdf:

            page = pdf.pages[page_number - 1]

            return page.extract_words(
                x_tolerance=2,
                y_tolerance=3
            )


advanced_table_extractor = AdvancedTableExtractor()
