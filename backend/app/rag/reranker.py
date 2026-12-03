import re


class Reranker:

    STOP_WORDS = {
        "what", "was", "is", "the", "of",
        "in", "for", "a", "an", "and",
        "to", "how", "did", "were",
        "company", "please", "tell", "me"
    }

    def tokenize(self, text):

        return {
            token
            for token in re.findall(
                r"\w+",
                text.lower()
            )
            if token not in self.STOP_WORDS
        }

    def rerank(
        self,
        question,
        documents,
        top_k=5
    ):

        if not documents:
            return []

        query_tokens = self.tokenize(question)

        max_rrf = max(
            doc.get("rrf_score", 0)
            for doc in documents
        ) or 1.0

        ranked = []

        for document in documents:

            result = dict(document)

            text_tokens = self.tokenize(
                result.get("text", "")
            )

            overlap = len(
                query_tokens.intersection(
                    text_tokens
                )
            )

            coverage = overlap / max(
                len(query_tokens), 1
            )

            normalized_rrf = (
                result.get("rrf_score", 0)
                / max_rrf
            )

            final_score = (
                0.75 * normalized_rrf
                + 0.25 * coverage
            )

            result["keyword_coverage"] = coverage
            result["rerank_score"] = final_score
            result["score"] = final_score

            ranked.append(result)

        ranked.sort(
            key=lambda doc: doc["rerank_score"],
            reverse=True
        )

        return ranked[:top_k]


reranker = Reranker()
