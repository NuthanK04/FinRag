"use client";

import { useState } from "react";
import { RefreshCw, Server, Brain, Database, Layers } from "lucide-react";
import { useDeveloperStatus } from "@/hooks/use-developer-status";
import { ServiceStatus } from "./service-status";
import { SystemStatistics } from "./system-statistics";
import { AgentArchitecture } from "./agent-architecture";
import { ExecutionMonitor } from "./execution-monitor";
import { MCPPanel } from "./mcp-panel";
import { APIExplorer } from "./api-explorer";

const tabs = ["Overview", "Architecture", "Executions", "MCP", "API Explorer"] as const;

export function DeveloperWorkspace() {
  const [tab, setTab] = useState<(typeof tabs)[number]>("Overview");

  const {
    backend,
    agent,
    financial,
    capabilities,
    documents,
    refreshAll,
  } = useDeveloperStatus();

  const refreshing = [
    backend, agent, financial, capabilities, documents
  ].some((query) => query.isFetching);

  const infrastructure = [
    { label: "Backend Framework", value: "FastAPI", icon: Server },
    { label: "Language Model", value: capabilities.data?.models.llm, icon: Brain },
    { label: "Embedding Model", value: capabilities.data?.models.embedding, icon: Layers },
    { label: "Vector Database", value: "Qdrant", icon: Database },
    { label: "Financial Database", value: "PostgreSQL", icon: Database },
    { label: "Agent Orchestration", value: agent.data?.workflow, icon: Brain },
  ];

  return (
    <div className="mx-auto max-w-7xl space-y-6 p-4 md:p-8">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-semibold tracking-tight">
            Developer Console
          </h1>
          <p className="mt-1 text-sm text-muted-foreground">
            Infrastructure, AI orchestration and system diagnostics
          </p>
        </div>

        <button
          onClick={() => refreshAll()}
          disabled={refreshing}
          className="flex items-center gap-2 rounded-lg border px-4 py-2 text-sm disabled:opacity-50"
        >
          <RefreshCw className={`size-4 ${refreshing ? "animate-spin" : ""}`} />
          Refresh
        </button>
      </div>

      <div className="flex flex-wrap gap-2 rounded-xl border bg-card p-2">
        {tabs.map((item) => (
          <button
            key={item}
            onClick={() => setTab(item)}
            aria-pressed={tab === item}
            className={`flex-1 rounded-lg px-4 py-3 text-sm ${
              tab === item
                ? "bg-primary text-primary-foreground"
                : "text-muted-foreground hover:bg-accent"
            }`}
          >
            {item}
          </button>
        ))}
      </div>

      {tab === "Overview" && (
        <>
          <div className="grid gap-4 md:grid-cols-3">
            <ServiceStatus
              name="Backend API"
              description="FastAPI endpoint availability"
              status={backend.data?.status}
              loading={backend.isPending}
              error={backend.isError}
            />

            <ServiceStatus
              name="Agent Workflow"
              description="LangGraph workflow readiness"
              status={agent.data?.status}
              loading={agent.isPending}
              error={agent.isError}
            />

            <ServiceStatus
              name="Financial Service"
              description="Financial database query health"
              status={financial.data?.status}
              loading={financial.isPending}
              error={financial.isError}
            />
          </div>

          <SystemStatistics
            financial={financial.isError ? undefined : financial.data}
            documents={documents.isError ? undefined : documents.data}
          />

          <section className="space-y-4">
            <h2 className="text-lg font-semibold">Configured Infrastructure</h2>

            <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
              {infrastructure.map((item) => (
                <article key={item.label} className="rounded-xl border bg-card p-5">
                  <item.icon className="mb-3 size-5 text-primary" />
                  <p className="text-xs text-muted-foreground">{item.label}</p>
                  <p className="mt-2 font-semibold">{item.value ?? "Unavailable"}</p>
                </article>
              ))}
            </div>
          </section>

          <section className="rounded-xl border bg-card p-6">
            <h2 className="font-semibold">AI Capabilities</h2>
            <div className="mt-4 grid gap-3 sm:grid-cols-2">
              {(capabilities.data?.capabilities ?? []).map((item) => (
                <div key={item} className="rounded-lg bg-muted p-3 text-sm">
                  {item}
                </div>
              ))}
            </div>
            {capabilities.isError && <p className="mt-3 text-sm">Capabilities unavailable.</p>}
          </section>

          <p className="text-xs text-muted-foreground">
            Health endpoints refresh every 30 seconds. Configured infrastructure does not imply independent service connectivity.
          </p>
        </>
      )}

      {tab === "Architecture" && <AgentArchitecture />}
      {tab === "Executions" && <ExecutionMonitor />}
      {tab === "MCP" && <MCPPanel />}
      {tab === "API Explorer" && <APIExplorer />}
    </div>
  );
}
