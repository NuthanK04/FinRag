import { linkCitations } from "@/lib/citation-utils";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { CheckCircle2, AlertTriangle } from "lucide-react";
import type { AgentResponse } from "@/types/agent";

export function ResearchAnswer({
  result,
}: {
  result: AgentResponse;
}) {
  const validated =
    result.validation_passed && result.response_valid;

  return (
    <section className="rounded-xl border bg-card p-6">
      <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
        <h2 className="text-lg font-semibold">Research Results</h2>

        <div className={`flex items-center gap-2 rounded-lg px-3 py-2 text-xs ${
          validated
            ? "bg-emerald-500/10 text-emerald-600 dark:text-emerald-400"
            : "bg-amber-500/10 text-amber-600 dark:text-amber-400"
        }`}>
          {validated ? (
            <CheckCircle2 className="size-4" />
          ) : (
            <AlertTriangle className="size-4" />
          )}
          {validated
            ? result.status === "partial"
              ? "Validated with limitations"
              : "Validation passed"
            : "Validation unsuccessful"}
        </div>
      </div>

      <div className="mb-5 rounded-lg bg-muted p-4 text-sm">
        {result.question}
      </div>

      <div className="space-y-3 break-words text-sm leading-relaxed">
        <ReactMarkdown
          remarkPlugins={[remarkGfm]}
          components={{
            a: ({ href, children }) => (
              <a
                href={href}
                target="_blank"
                rel="noopener noreferrer"
                className="mx-0.5 rounded bg-primary/10 px-1.5 py-0.5 text-xs font-semibold text-primary hover:underline"
              >
                {children}
              </a>
            ),
            h2: ({ children }) => (
              <h2 className="mb-3 mt-5 text-xl font-semibold">{children}</h2>
            ),
            h3: ({ children }) => (
              <h3 className="mb-2 mt-4 text-base font-semibold">{children}</h3>
            ),
            p: ({ children }) => (
              <p className="my-3 leading-relaxed">{children}</p>
            ),
            ul: ({ children }) => (
              <ul className="my-3 list-disc space-y-2 pl-5">{children}</ul>
            ),
            ol: ({ children }) => (
              <ol className="my-3 list-decimal space-y-2 pl-5">{children}</ol>
            ),
            table: ({ children }) => (
              <div className="overflow-x-auto">
                <table className="my-4 w-full border-collapse">{children}</table>
              </div>
            ),
            th: ({ children }) => (
              <th className="border bg-muted p-3 text-left">{children}</th>
            ),
            td: ({ children }) => (
              <td className="border p-3">{children}</td>
            ),
          }}
        >
          {linkCitations(result.answer, result.sources)}
        </ReactMarkdown>
      </div>

      <div className="mt-6 border-t pt-4 text-xs text-muted-foreground">
        Execution time: {(result.duration_ms / 1000).toFixed(3)} seconds
      </div>
    </section>
  );
}
