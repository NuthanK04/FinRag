"use client";

import { useState } from "react";
import { Code2 } from "lucide-react";

const endpoints = [
  "/api/system/health",
  "/api/agent/health",
  "/api/agent/capabilities",
  "/api/financial/health",
  "/api/financial/companies",
  "/api/documents",
];

export function APIExplorer() {
  const [endpoint, setEndpoint] = useState(endpoints[0]);
  const [output, setOutput] = useState("");
  const [loading, setLoading] = useState(false);

  async function execute() {
    setLoading(true);
    setOutput("");

    try {
      const started = performance.now();
      const response = await fetch(endpoint, {
        cache: "no-store",
        signal: AbortSignal.timeout(15000),
      });
      const data = await response.json();

      setOutput(
        `HTTP ${response.status} | ${(performance.now() - started).toFixed(0)} ms\n\n${JSON.stringify(data, null, 2)}`
      );
    } catch (error) {
      setOutput(error instanceof Error ? error.message : "Request failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="space-y-4 rounded-xl border bg-card p-6">
      <div className="flex items-center gap-3">
        <Code2 className="size-5 text-primary" />
        <h2 className="font-semibold">API Explorer</h2>
      </div>

      <p className="text-sm text-muted-foreground">
        Inspect live responses from read-only FinRAG API endpoints.
      </p>

      <div className="flex flex-wrap gap-3">
        <span className="rounded-lg bg-emerald-500/10 px-3 py-3 text-xs font-semibold text-emerald-600 dark:text-emerald-400">
          GET
        </span>

        <select
          value={endpoint}
          onChange={(event) => setEndpoint(event.target.value)}
          disabled={loading}
          aria-label="API endpoint"
          className="min-w-0 flex-1 rounded-lg border bg-background p-3 font-mono text-xs"
        >
          {endpoints.map((item) => (
            <option key={item} value={item}>{item}</option>
          ))}
        </select>

        <button
          onClick={execute}
          disabled={loading}
          className="rounded-lg bg-primary px-5 py-3 text-sm text-primary-foreground disabled:opacity-50"
        >
          {loading ? "Running..." : "Execute"}
        </button>
      </div>

      <pre className="max-h-96 min-h-32 overflow-auto rounded-xl bg-muted p-4 text-xs">
        {output || "Execute a request to inspect its response."}
      </pre>
    </section>
  );
}
