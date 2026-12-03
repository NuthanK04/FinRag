import re

from decimal import Decimal, InvalidOperation


class FinancialStatementParser:

    def parse_number(self, value):

        if value is None:
            return None

        text = str(value).strip()

        if text in {"", "-", "—", "–", "N/A"}:
            return None

        text = text.replace("₹", "").strip()
        text = text.replace("−", "-")

        negative = (
            text.startswith("(")
            and text.endswith(")")
        )

        if negative:
            text = text[1:-1].strip()

        pattern = (
            r"-?(?:\d+|"
            r"\d{1,3}(?:,\d{3})+|"
            r"\d{1,2}(?:,\d{2})*,\d{3})"
            r"(?:\.\d+)?"
        )

        if not re.fullmatch(pattern, text):
            return None

        text = text.replace(",", "")

        try:

            number = Decimal(text)

            return -number if negative else number

        except InvalidOperation:

            return None

    def normalize_label(self, label):

        text = label.lower().strip()

        text = re.sub(r"\s+", " ", text)

        return text

    def detect_metric(self, label):

        label = self.normalize_label(label)

        metrics = {
            "revenue": [
                "revenue",
                "revenue from operations",
                "total revenue from operations",
                "revenues"
            ],
            "profit_before_tax": [
                "profit before tax"
            ],
            "net_profit": [
                "profit for the year",
                "profit after tax",
                "net profit"
            ],
            "total_assets": [
                "total assets"
            ],
            "total_equity": [
                "total equity"
            ],
            "current_assets": [
                "total current assets",
                "current assets"
            ],
            "current_liabilities": [
                "total current liabilities",
                "current liabilities"
            ],
            "cash_and_equivalents": [
                "cash and cash equivalents"
            ],
            "operating_profit": [
                "operating profit"
            ],
            "eps": [
                "basic earnings per share",
                "basic earnings per share (in ₹)"
            ]
        }

        for metric, aliases in metrics.items():

            if label in aliases:
                return metric

        return None


statement_parser = FinancialStatementParser()
