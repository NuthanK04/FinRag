import re
from app.agents.risk_taxonomy import RISK_TAXONOMY


class RiskClassifier:

    def classify(self, text):
        normalized = " ".join(text.lower().split())
        categories = []

        for category, keywords in RISK_TAXONOMY.items():
            matches = [
                keyword for keyword in keywords
                if re.search(
                    r"\b" + re.escape(keyword) + r"\b",
                    normalized
                )
            ]

            if matches:
                categories.append({
                    "category": category,
                    "matched_keywords": matches,
                    "match_count": len(matches)
                })

        return sorted(
            categories,
            key=lambda item: item["match_count"],
            reverse=True
        )


risk_classifier = RiskClassifier()
