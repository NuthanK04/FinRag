import {
  CheckCircle2,
  AlertTriangle,
  XCircle,
  Network,
} from "lucide-react";

import type { AgentExecutionTrace } from "@/types/agent";

export function AgentTrace({
  trace,
}: {
  trace: AgentExecutionTrace[];
}) {
  return (
    <section className="rounded-xl border bg-card p-5">
      <div className="mb-5 flex items-center gap-2">
        <Network className="size-5 text-primary" />
        <h2 className="font-semibold">Agent Execution</h2>
      </div>

      <div className="space-y-3">
        {trace.map((step, index) => {
          const successful = ["completed", "generated"].includes(step.status);
          const partial = ["partial", "unavailable"].includes(step.status);

          const Icon = successful
            ? CheckCircle2
            : partial
              ? AlertTriangle
              : XCircle;

          return (
            <div
              key={`${step.agent}-${index}`}
              className="flex items-center gap-3 rounded-lg border p-3"
            >
              <Icon className={`size-5 shrink-0 ${
                successful
                  ? "text-emerald-500"
                  : partial
                    ? "text-amber-500"
                    : "text-destructive"
              }`} />

              <div className="min-w-0 flex-1">
                <p className="text-sm font-medium capitalize">
                  {step.agent.replaceAll("_", " ")}
                </p>
                <p className="text-xs capitalize text-muted-foreground">
                  {step.status.replaceAll("_", " ")}
                </p>
              </div>

              <span className="text-xs tabular-nums text-muted-foreground">
                {step.duration_ms.toFixed(2)} ms
              </span>
            </div>
          );
        })}
      </div>
    </section>
  );
}
