import { Plug } from "lucide-react";

const tools = [
  "get_finrag_health",
  "get_finrag_capabilities",
  "ask_finrag",
  "list_companies",
  "get_financial_metrics",
  "get_financial_summary",
  "calculate_ratios",
  "get_financial_growth",
  "compare_companies",
  "get_financial_history",
  "research_annual_reports",
  "analyze_company_risks",
];

export function MCPPanel() {
  return (
    <section className="rounded-xl border bg-card p-6">
      <div className="flex items-center gap-3">
        <div className="rounded-lg bg-primary/10 p-3">
          <Plug className="size-6 text-primary" />
        </div>
        <div>
          <h2 className="font-semibold">Model Context Protocol</h2>
          <p className="text-xs text-muted-foreground">
            External AI client integration
          </p>
        </div>
      </div>

      <div className="mt-6 grid gap-3 sm:grid-cols-3">
        {[
          ["Transport", "stdio"],
          ["Framework", "FastMCP"],
          ["Implemented Tools", String(tools.length)],
        ].map(([label, value]) => (
          <div key={label} className="rounded-lg border p-4">
            <p className="text-xs text-muted-foreground">{label}</p>
            <p className="mt-2 font-semibold">{value}</p>
          </div>
        ))}
      </div>

      <h3 className="mb-3 mt-6 text-sm font-semibold">Available Tools</h3>

      <div className="grid gap-2 md:grid-cols-2">
        {tools.map((tool) => (
          <div key={tool} className="break-all rounded-lg bg-muted p-3 font-mono text-xs">
            {tool}
          </div>
        ))}
      </div>

      <h3 className="mb-3 mt-6 text-sm font-semibold">Local Server Command</h3>

      <pre className="overflow-x-auto rounded-lg bg-muted p-4 text-xs">
        python -m app.mcp.server
      </pre>

      <p className="mt-3 text-xs text-muted-foreground">
        Run from the backend directory with the Python environment activated.
        MCP connectivity is not monitored by this dashboard.
      </p>
    </section>
  );
}
