import re
import pymupdf


class StatementFinder:

    STATEMENTS = {
        "balance_sheet": [
            "consolidated balance sheet",
            "consolidated statement of financial position"
        ],
        "income_statement": [
            "consolidated statement of profit and loss",
            "consolidated statement of profit or loss",
            "consolidated income statement",
            "consolidated statement of income"
        ],
        "cash_flow": [
            "consolidated statement of cash flows",
            "consolidated cash flow statement"
        ]
    }

    def find_pages(self, file_path):

        results = {
            name: []
            for name in self.STATEMENTS
        }

        with pymupdf.open(file_path) as pdf:

            for index, page in enumerate(pdf):

                text = page.get_text().lower()

                text = re.sub(r"\s+", " ", text)

                for name, keywords in self.STATEMENTS.items():

                    if any(
                        keyword in text
                        for keyword in keywords
                    ):

                        results[name].append(index + 1)

        return results


statement_finder = StatementFinder()
