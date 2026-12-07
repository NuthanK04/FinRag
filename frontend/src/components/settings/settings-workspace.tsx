"use client";

import { useState } from "react";
import { useTheme } from "next-themes";
import { useSyncExternalStore } from "react";
import { Sun, Moon, Monitor, Trash2, Download, Shield, Info } from "lucide-react";
import { getResearchHistory, clearResearchHistory } from "@/lib/research-history";

const subscribe = () => () => {};

const themes = [
  { value: "light", label: "Light", icon: Sun },
  { value: "dark", label: "Dark", icon: Moon },
  { value: "system", label: "System", icon: Monitor },
];

export function SettingsWorkspace() {
  const { theme, setTheme } = useTheme();
  const mounted = useSyncExternalStore(subscribe, () => true, () => false);
  const [message, setMessage] = useState("");

  function exportHistory() {
    const history = getResearchHistory();

    if (!history.length) {
      setMessage("No research history available to export.");
      return;
    }

    const blob = new Blob(
      [JSON.stringify(history, null, 2)],
      { type: "application/json" }
    );

    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = `finrag-history-${new Date().toISOString().slice(0, 10)}.json`;
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);

    setMessage("Research history export requested.");
  }

  function clearHistory() {
    if (!window.confirm("Permanently delete all locally saved research?")) return;

    setMessage(
      clearResearchHistory()
        ? "Research history cleared successfully."
        : "Unable to clear research history."
    );
  }

  return (
    <div className="mx-auto max-w-5xl space-y-6 p-4 md:p-8">
      <div>
        <h1 className="text-2xl font-semibold tracking-tight">Settings</h1>
        <p className="mt-1 text-sm text-muted-foreground">
          Manage your FinRAG experience and local data.
        </p>
      </div>

      <section className="space-y-5 rounded-xl border bg-card p-6">
        <div>
          <h2 className="font-semibold">Appearance</h2>
          <p className="mt-1 text-sm text-muted-foreground">
            Choose your preferred application theme.
          </p>
        </div>

        <div className="grid gap-3 sm:grid-cols-3">
          {themes.map((item) => (
            <button
              key={item.value}
              onClick={() => setTheme(item.value)}
              disabled={!mounted}
              aria-pressed={mounted && theme === item.value}
              className={`flex flex-col items-center gap-3 rounded-xl border p-6 transition-colors ${
                mounted && theme === item.value
                  ? "border-primary bg-primary/10"
                  : "hover:bg-accent"
              }`}
            >
              <item.icon className="size-7" />
              <span className="text-sm font-medium">{item.label}</span>
            </button>
          ))}
        </div>
      </section>

      <section className="space-y-5 rounded-xl border bg-card p-6">
        <div>
          <h2 className="font-semibold">Data Management</h2>
          <p className="mt-1 text-sm text-muted-foreground">
            Manage research sessions stored in this browser.
          </p>
        </div>

        <div className="flex flex-wrap items-center justify-between gap-4 border-b pb-5">
          <div>
            <p className="text-sm font-medium">Export Research History</p>
            <p className="mt-1 text-xs text-muted-foreground">
              Download saved answers, citations and execution traces as JSON.
            </p>
          </div>

          <button
            onClick={exportHistory}
            className="flex items-center gap-2 rounded-lg border px-4 py-2 text-sm hover:bg-accent"
          >
            <Download className="size-4" />
            Export
          </button>
        </div>

        <div className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm font-medium">Clear Research History</p>
            <p className="mt-1 text-xs text-muted-foreground">
              Permanently remove saved research from this browser.
            </p>
          </div>

          <button
            onClick={clearHistory}
            className="flex items-center gap-2 rounded-lg border border-destructive/30 px-4 py-2 text-sm text-destructive hover:bg-destructive/10"
          >
            <Trash2 className="size-4" />
            Clear History
          </button>
        </div>

        {message && (
          <p role="status" className="rounded-lg bg-muted p-3 text-sm">
            {message}
          </p>
        )}
      </section>

      <section className="space-y-4 rounded-xl border bg-card p-6">
        <div className="flex items-center gap-3">
          <Shield className="size-5 text-primary" />
          <h2 className="font-semibold">Privacy and Data Storage</h2>
        </div>

        <div className="space-y-3 text-sm text-muted-foreground">
          <p>Research history is stored locally in your browser.</p>
          <p>A maximum of 50 validated research sessions are retained.</p>
          <p>Research questions are sent to the configured backend for processing.</p>
          <p>Local research history is not encrypted or synchronized across devices.</p>
          <p>Clearing browser history does not delete backend logs or financial datasets.</p>
        </div>
      </section>

      <section className="space-y-5 rounded-xl border bg-card p-6">
        <div className="flex items-center gap-3">
          <Info className="size-5 text-primary" />
          <h2 className="font-semibold">About FinRAG</h2>
        </div>

        <div className="space-y-4">
          {[
            ["Application", "FinRAG"],
            ["Version", "1.0.0"],
            ["Frontend", "Next.js and TypeScript"],
            ["Backend", "FastAPI"],
            ["AI Orchestration", "LangGraph"],
            ["Financial Database", "PostgreSQL"],
            ["Vector Database", "Qdrant"],
            ["Integration Protocol", "MCP"],
            ["Developer", "Nuthan K"],
          ].map(([label, value]) => (
            <div key={label} className="flex flex-wrap justify-between gap-3 border-b pb-3 text-sm">
              <span className="text-muted-foreground">{label}</span>
              <span className="font-medium">{value}</span>
            </div>
          ))}
        </div>

        <p className="text-xs text-muted-foreground">
          FinRAG is an AI-powered financial intelligence platform for research and educational purposes. It does not provide personalized investment advice.
        </p>
      </section>
    </div>
  );
}
