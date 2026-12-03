class RankFusion:

    def fuse(
        self,
        dense_results,
        sparse_results,
        top_k=10,
        k=60
    ):

        scores = {}
        documents = {}
        methods = {}

        rankings = [
            ("dense", dense_results),
            ("bm25", sparse_results)
        ]

        for method, results in rankings:

            seen = set()

            for rank, document in enumerate(
                results,
                start=1
            ):

                chunk_id = document.get("chunk_id")

                if not chunk_id or chunk_id in seen:
                    continue

                seen.add(chunk_id)

                documents[chunk_id] = dict(document)

                scores[chunk_id] = (
                    scores.get(chunk_id, 0.0)
                    + 1.0 / (k + rank)
                )

                methods.setdefault(
                    chunk_id, []
                ).append(method)

        ranked_ids = sorted(
            scores,
            key=scores.get,
            reverse=True
        )

        results = []

        for chunk_id in ranked_ids[:top_k]:

            document = documents[chunk_id]

            document["rrf_score"] = scores[chunk_id]
            document["score"] = scores[chunk_id]

            document["retrieval_methods"] = (
                methods[chunk_id]
            )

            results.append(document)

        return results


rank_fusion = RankFusion()
