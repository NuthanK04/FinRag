import re


class QueryUnderstanding:

    COMPANIES = {
        "TCS": [
            "tcs",
            "tata consultancy services"
        ],
        "Infosys": [
            "infosys",
            "infy"
        ],
        "Wipro": [
            "wipro"
        ],
        "HCLTech": [
            "hcltech",
            "hcl tech",
            "hcl technologies",
            "hcl"
        ],
        "Tech Mahindra": [
            "tech mahindra",
            "techm",
            "tech mahindra limited"
        ]
    }

    METRICS = {
        "revenue": [
            "revenue",
            "sales",
            "turnover"
        ],
        "net_profit": [
            "net profit",
            "profit after tax",
            "pat",
            "net income"
        ],
        "operating_profit": [
            "operating profit",
            "ebit"
        ],
        "ebitda": ["ebitda"],
        "assets": ["assets"],
        "liabilities": ["liabilities"],
        "equity": ["equity"],
        "cash_flow": ["cash flow"],
        "debt": ["debt", "borrowings"],
        "eps": ["eps", "earnings per share"],
        "roe": ["roe", "return on equity"],
        "roa": ["roa", "return on assets"],
        "dividend": ["dividend"],
        "profit_margin": ["profit margin"],
        "revenue_growth": ["revenue growth"]
    }

    @staticmethod
    def contains(text, phrase):

        return bool(
            re.search(
                r"\b" + re.escape(phrase) + r"\b",
                text
            )
        )

    def detect_companies(self, question):

        text = question.lower()
        companies = []

        for company, aliases in self.COMPANIES.items():

            if any(
                self.contains(text, alias)
                for alias in aliases
            ):
                companies.append(company)

        return companies

    def detect_financial_years(self, question):

        text = question.lower()
        years = []

        pattern = r"\b(20\d{2})\s*[-–/]\s*(20\d{2}|\d{2})\b"

        for start, end in re.findall(pattern, text):

            year = f"{start}-{end[-2:]}"

            if year not in years:
                years.append(year)

        if not years:

            matches = re.findall(
                r"\bfy\s*(20\d{2}|\d{2})\b",
                text
            )

            for match in matches:

                end_year = int(match)

                if end_year < 100:
                    end_year += 2000

                year = (
                    f"{end_year - 1}-"
                    f"{str(end_year)[-2:]}"
                )

                if year not in years:
                    years.append(year)

        return years

    def detect_metrics(self, question):

        text = question.lower()
        metrics = []

        for metric, aliases in self.METRICS.items():

            if any(
                self.contains(text, alias)
                for alias in aliases
            ):
                metrics.append(metric)

        return metrics

    def detect_statement_type(self, question):

        text = question.lower()

        if "consolidated" in text:
            return "consolidated"

        if "standalone" in text:
            return "standalone"

        return None

    def detect_intent(self, question, companies):

        text = question.lower()

        if len(companies) > 1 or any(
            self.contains(text, word)
            for word in [
                "compare", "versus", "vs",
                "comparison"
            ]
        ):
            return "comparison"

        if any(
            self.contains(text, word)
            for word in [
                "risk", "risks", "challenges",
                "threats", "uncertainty"
            ]
        ):
            return "risk_analysis"

        if any(
            self.contains(text, word)
            for word in [
                "calculate", "ratio",
                "compute", "margin"
            ]
        ):
            return "financial_calculation"

        if any(
            self.contains(text, word)
            for word in [
                "summarize", "summary",
                "overview"
            ]
        ):
            return "summary"

        return "financial_lookup"

    def analyze(self, question):

        companies = self.detect_companies(question)

        return {
            "question": question,
            "companies": companies,
            "financial_years":
                self.detect_financial_years(question),
            "metrics":
                self.detect_metrics(question),
            "statement_type":
                self.detect_statement_type(question),
            "intent":
                self.detect_intent(question, companies)
        }


query_understanding = QueryUnderstanding()
