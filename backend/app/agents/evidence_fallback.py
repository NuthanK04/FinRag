import re

from app.agents.evidence_mapper import evidence_mapper


class EvidenceFallback:

    def generate(self, state):

        if not state.get("validation_passed"):
            return ""

        evidence = evidence_mapper.build(state)
        mapping = evidence["evidence_map"]

        lines = []
        seen = set()

        ids = sorted(
            mapping,
            key=lambda sid: (not sid.startswith("K"), sid)
        )

        for sid in ids:
            if not re.fullmatch(r"[RK]\d+", sid):
                continue

            text = " ".join(mapping[sid].split())

            if len(text) < 40 or text in seen:
                continue

            excerpt = text[:450]

            if len(text) > 450:
                excerpt = excerpt.rsplit(" ", 1)[0] + "..."

            if re.search(r"\[[FRK]\d+\]", excerpt):
                continue

            seen.add(text)

            lines.append(
                f'- Evidence excerpt: "{excerpt}" [{sid}]'
            )

            if len(lines) >= 4:
                break

        return "\n".join(lines)


evidence_fallback = EvidenceFallback()
