import { ArrowDown, Brain, Database, Search, ShieldCheck } from "lucide-react";

export function AgentArchitecture() {
  return (
    <section className="rounded-xl border bg-card p-6">
      <h2 className="text-lg font-semibold">Agent Architecture</h2>
      <p className="mt-1 text-sm text-muted-foreground">
        LangGraph-powered financial intelligence workflow
      </p>

      <div className="mx-auto mt-8 flex max-w-3xl flex-col items-center gap-4">
        <div className="w-full max-w-xs rounded-xl border bg-muted p-4 text-center text-sm font-medium">
          User Financial Query
        </div>

        <ArrowDown className="size-5 text-muted-foreground" />

        <div className="w-full max-w-xs rounded-xl border border-primary/30 bg-primary/10 p-4 text-center">
          <Brain className="mx-auto mb-2 size-6 text-primary" />
          <p className="font-semibold">Supervisor Agent</p>
          <p className="mt-1 text-xs text-muted-foreground">
            Intent detection and agent routing
          </p>
        </div>

        <ArrowDown className="size-5 text-muted-foreground" />

        <div className="grid w-full gap-3 sm:grid-cols-3">
          {[
            { name: "Financial Agent", icon: Database, description: "Verified financial calculations" },
            { name: "Research Agent", icon: Search, description: "Hybrid document retrieval" },
            { name: "Risk Agent", icon: ShieldCheck, description: "Evidence-based risk analysis" },
          ].map((agent) => (
            <div key={agent.name} className="rounded-xl border p-4 text-center">
              <agent.icon className="mx-auto mb-3 size-6 text-primary" />
              <p className="text-sm font-semibold">{agent.name}</p>
              <p className="mt-2 text-xs text-muted-foreground">{agent.description}</p>
            </div>
          ))}
        </div>

        <p className="text-center text-xs text-muted-foreground">
          Selected domain agents execute sequentially
        </p>

        <ArrowDown className="size-5 text-muted-foreground" />

        <div className="w-full max-w-xs rounded-xl border border-emerald-500/30 bg-emerald-500/5 p-4 text-center">
          <ShieldCheck className="mx-auto mb-2 size-6 text-emerald-500" />
          <p className="font-semibold">Validation Agent</p>
          <p className="mt-1 text-xs text-muted-foreground">
            Financial evidence and citation validation
          </p>
        </div>

        <ArrowDown className="size-5 text-muted-foreground" />

        <div className="w-full max-w-xs rounded-xl border bg-muted p-4 text-center">
          <p className="font-semibold">Response Agent and Guard</p>
          <p className="mt-1 text-xs text-muted-foreground">
            Response generation, checks and fallback
          </p>
        </div>

        <ArrowDown className="size-5 text-muted-foreground" />

        <div className="w-full max-w-xs rounded-xl bg-primary p-4 text-center text-sm font-medium text-primary-foreground">
          Evidence-based Financial Response
        </div>
      </div>
    </section>
  );
}
