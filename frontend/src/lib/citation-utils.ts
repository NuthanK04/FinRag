import type { AgentSource } from "@/types/agent";
import { getDocumentUrl } from "@/lib/document-utils";

export function linkCitations(
  answer: string,
  sources: AgentSource[]
): string {
  const sourceMap = new Map(
    sources.map((source) => [source.source_id, source])
  );

  return answer.replace(
    /\[([FRK]\d+)\]/g,
    (original, id: string) => {
      const source = sourceMap.get(id);

      if (!source) return original;

      const url = getDocumentUrl(source.source, source.page);

      return `[${id}](${url})`;
    }
  );
}
