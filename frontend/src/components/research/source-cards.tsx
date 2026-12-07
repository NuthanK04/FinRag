import { FileText, ExternalLink } from "lucide-react";
import type { AgentSource } from "@/types/agent";
import { getDocumentUrl } from "@/lib/document-utils";

export function SourceCards({
  sources,
}: {
  sources: AgentSource[];
}) {
  return (
    <section className="rounded-xl border bg-card p-5">
      <h2 className="mb-1 font-semibold">
        Source Citations ({sources.length})
      </h2>

      <p className="mb-4 text-xs text-muted-foreground">
        Explore the original documents behind this answer.
      </p>

      {sources.length === 0 && (
        <p className="text-sm text-muted-foreground">
          No verified sources available.
        </p>
      )}

      <div className="grid gap-3 sm:grid-cols-2">
        {sources.map((source) => (
          <a
            key={source.source_id}
            href={getDocumentUrl(source.source, source.page)}
            target="_blank"
            rel="noopener noreferrer"
            className="group block rounded-xl border p-4 transition-colors hover:border-primary/50 hover:bg-accent/30"
          >
            <div className="flex items-center gap-2">
              <FileText className="size-5 text-primary" />

              <span className="rounded bg-accent px-2 py-1 text-xs font-medium">
                {source.source_id}
              </span>

              <span className="text-sm font-semibold">
                {source.company}
              </span>

              <ExternalLink className="ml-auto size-4 text-muted-foreground" />
            </div>

            <p className="mt-3 text-sm font-medium">
              Annual Report
            </p>

            <p className="mt-1 text-xs text-muted-foreground">
              Financial year {source.financial_year}
            </p>

            <p className="mt-1 text-xs text-muted-foreground">
              PDF page {source.page}
            </p>

            {source.metric && (
              <p className="mt-2 text-xs capitalize text-muted-foreground">
                {source.metric.replaceAll("_", " ")}
              </p>
            )}

            <p className="mt-4 text-xs font-medium text-primary">
              View original report
            </p>
          </a>
        ))}
      </div>
    </section>
  );
}
