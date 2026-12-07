"use client";

import { Sparkles, LoaderCircle, AlertCircle, ChevronDown } from "lucide-react";
import { useAgentResearch } from "@/hooks/use-agent-research";
import { ResearchInput } from "@/components/research/research-input";
import { ResearchAnswer } from "@/components/research/research-answer";
import { AgentTrace } from "@/components/research/agent-trace";
import { SourceCards } from "@/components/research/source-cards";

export function ResearchWorkspace() {
  const research = useAgentResearch();

  return (
    <div className="mx-auto max-w-5xl space-y-6">
      <div className="py-8 text-center md:py-12">
        <div className="mx-auto mb-5 flex size-14 items-center justify-center rounded-2xl bg-accent">
          <Sparkles className="size-7 text-primary" />
        </div>

        <h1 className="text-3xl font-semibold tracking-tight md:text-4xl">
          What would you like to research?
        </h1>

        <p className="mx-auto mt-3 max-w-xl text-sm leading-relaxed text-muted-foreground">
          Explore companies, understand financial performance and
          discover insights backed by annual reports.
        </p>
      </div>

      <ResearchInput
        loading={research.isPending}
        onSubmit={(question) => research.mutate({ question })}
      />

      {research.isPending && (
        <div role="status" className="rounded-xl border bg-card p-8 text-center">
          <LoaderCircle className="mx-auto mb-4 size-8 animate-spin text-primary" />
          <h2 className="font-semibold">Researching your question</h2>
          <p className="mt-2 text-sm text-muted-foreground">
            Finding relevant financial information and checking sources.
            Complex research may take a few minutes.
          </p>
        </div>
      )}

      {research.isError && (
        <div role="alert" className="rounded-xl border bg-card p-5">
          <div className="flex items-center gap-2">
            <AlertCircle className="size-5 text-destructive" />
            <h2 className="font-semibold">Research could not be completed</h2>
          </div>
          <p className="mt-2 text-sm text-muted-foreground">
            Please check the backend connection and try again.
          </p>
        </div>
      )}

      {research.data && (
        <div className="space-y-5">
          <ResearchAnswer result={research.data} />

          <SourceCards sources={research.data.sources} />

          <details className="group rounded-xl border bg-card">
            <summary className="flex cursor-pointer list-none items-center justify-between p-5 text-sm font-medium">
              How this answer was generated
              <ChevronDown className="size-4 transition-transform group-open:rotate-180" />
            </summary>
            <div className="px-4 pb-4">
              <AgentTrace trace={research.data.execution_trace} />
            </div>
          </details>
        </div>
      )}

      <p className="text-center text-xs leading-relaxed text-muted-foreground">
        FinRAG provides financial research based on available documents.
        Always review the original sources before making decisions.
      </p>
    </div>
  );
}
