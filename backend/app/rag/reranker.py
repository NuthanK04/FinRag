import re


class Reranker:
    STOP_WORDS = set('what was is the of in for a an and to how did were company please tell me explain summarize compare annual report fy'.split())

    def tokenize(self, text):
        tokens = set(re.findall(r'\b[^\W\d_]+\b', text.lower())) - self.STOP_WORDS
        return {t[:-1] if len(t) > 4 and t.endswith('s') else t for t in tokens}

    def rerank(self, question, documents, top_k=5):
        query_tokens = self.tokenize(question)
        max_rrf = max((d.get('rrf_score', 0) for d in documents), default=0) or 1.0
        ranked = []
        for document in documents:
            result = dict(document)
            text = result.get('text', '')
            # Ignore URLs and recurring report labels when scoring, not in citations.
            cleaned = re.sub(r'https?://\S+', ' ', text)
            cleaned = re.sub(r'\b(?:integrated\s+)?annual\s+report\b', ' ', cleaned, flags=re.I)
            tokens = self.tokenize(cleaned)
            if len(tokens) < 8:
                continue
            overlap = len(query_tokens & tokens)
            coverage = overlap / max(len(query_tokens), 1)
            if query_tokens and not overlap:
                continue
            score = 0.45 * result.get('rrf_score', 0) / max_rrf + 0.55 * coverage
            result.update(keyword_coverage=coverage, rerank_score=score, score=score)
            ranked.append(result)
        return sorted(ranked, key=lambda d: d['score'], reverse=True)[:top_k]


reranker = Reranker()
