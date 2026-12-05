from app.agents.context_builder import context_builder


class EvidenceMapper:

    def build(self, state):

        context = context_builder.build(state)

        allowed = set(context["citation_ids"])

        evidence = {}

        results = (
            state.get("research_results", [])
            + state.get("risk_results", [])
        )

        for item in results:

            sid = item.get("source_id")

            if sid in allowed:

                evidence[sid] = " ".join(
                    item["text"].split()
                )

        return {
            **context,
            "evidence_map": evidence
        }


evidence_mapper = EvidenceMapper()
