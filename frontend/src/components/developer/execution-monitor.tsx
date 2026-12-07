"use client";

import { useQuery } from "@tanstack/react-query";
import { Activity, Clock } from "lucide-react";
import { getResearchHistory } from "@/lib/research-history";

export function ExecutionMonitor() {
  const { data: history = [], isPending } = useQuery({
    queryKey: ["developer", "execution-history"],
    queryFn: async () => getResearchHistory(),
    refetchOnMount: "always",
    refetchInterval: 10000,
  });

  const average = history.length
    ? history.reduce((total, item) => total + item.result.duration_ms, 0) / history.length / 1000
    : null;

  return (
    <section className="space-y-4">
      <div>
        <h2 className="text-lg font-semibold">Agent Execution Monitor</h2>
        <p className="text-sm text-muted-foreground">
          Execution traces from locally saved validated research
        </p>
      </div>

      <div className="grid gap-4 sm:grid-cols-3">
        {[
          { label: "Saved Executions", value: history.length },
          { label: "Average Execution Time", value: average === null ? "Unavailable" : `${average.toFixed(2)}s` },
          { label: "Latest Execution", value: history.length ? `${(history[0].result.duration_ms / 1000).toFixed(2)}s` : "Unavailable" },
        ].map((item) => (
          <article key={item.label} className="rounded-xl border bg-card p-5">
            <p className="text-xs text-muted-foreground">{item.label}</p>
            <p className="mt-3 text-2xl font-semibold">{item.value}</p>
          </article>
        ))}
      </div>

      {isPending && <p className="text-sm">Loading execution history...</p>}

      {!isPending && history.length === 0 && (
        <div className="rounded-xl border bg-card p-10 text-center">
          <Activity className="mx-auto mb-3 size-8 text-muted-foreground" />
          <p className="text-sm">No saved executions yet.</p>
          <p className="mt-2 text-xs text-muted-foreground">
            Run a financial research query to generate execution traces.
          </p>
        </div>
      )}

      {history.slice(0, 10).map((item) => (
        <details key={item.id} className="rounded-xl border bg-card p-5">
          <summary className="cursor-pointer text-sm font-medium">
            {item.question}
          </summary>

          <div className="mt-3 flex flex-wrap gap-4 text-xs text-muted-foreground">
            <span>{new Date(item.created_at).toLocaleString()}</span>
            <span>{item.result.status}</span>
            <span>{(item.result.duration_ms / 1000).toFixed(2)}s</span>
          </div>

          <div className="mt-4 space-y-2">
            {item.result.execution_trace.map((trace, index) => (
              <div key={index} className="flex flex-wrap items-center gap-3 rounded-lg border p-3 text-xs">
                <Activity className="size-4 text-primary" />
                <span className="flex-1 font-medium">{trace.agent}</span>
                <span>{trace.status}</span>
                <Clock className="size-3 text-muted-foreground" />
                <span>{trace.duration_ms.toFixed(1)} ms</span>
              </div>
            ))}
          </div>
        </details>
      ))}

      <p className="text-xs text-muted-foreground">
        This monitor does not include failed or unsaved requests and is not a server-wide audit log.
      </p>
    </section>
  );
}
