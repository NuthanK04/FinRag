"use client";

import { useState, useSyncExternalStore } from "react";
import { History, Search, Trash2, MessageSquare, ArrowLeft } from "lucide-react";
import { getResearchHistory, deleteResearch, clearResearchHistory } from "@/lib/research-history";
import { ResearchAnswer } from "@/components/research/research-answer";
import { SourceCards } from "@/components/research/source-cards";
import type { ResearchHistoryItem } from "@/types/history";

const subscribe = () => () => {};

export function HistoryWorkspace() {
  const mounted = useSyncExternalStore(subscribe, () => true, () => false);
  const [revision, setRevision] = useState(0);

  return mounted ? (
    <HistoryContent
      key={revision}
      refresh={() => setRevision((value) => value + 1)}
    />
  ) : (
    <p className="p-8 text-sm text-muted-foreground">Loading history...</p>
  );
}

function HistoryContent({ refresh }: { refresh: () => void }) {
  const [items] = useState(getResearchHistory);
  const [search, setSearch] = useState("");
  const [selected, setSelected] = useState<ResearchHistoryItem | null>(null);
  const [error, setError] = useState("");

  const filtered = items.filter((item) =>
    item.question.toLowerCase().includes(search.toLowerCase())
  );

  if (selected) {
    return (
      <div className="mx-auto max-w-5xl space-y-5 p-4 md:p-8">
        <button
          onClick={() => setSelected(null)}
          className="flex items-center gap-2 text-sm text-muted-foreground hover:text-foreground"
        >
          <ArrowLeft className="size-4" />
          Back to history
        </button>

        <ResearchAnswer result={selected.result} />
        <SourceCards sources={selected.result.sources} />
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-5xl space-y-6 p-4 md:p-8">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-semibold">Research History</h1>
          <p className="mt-1 text-sm text-muted-foreground">
            Revisit your previous financial research.
          </p>
        </div>

        {items.length > 0 && (
          <button
            onClick={() => {
              if (window.confirm("Delete all saved research?")) {
                if (clearResearchHistory()) refresh();
                else setError("Unable to clear history.");
              }
            }}
            className="flex items-center gap-2 rounded-lg border px-4 py-2 text-sm text-destructive"
          >
            <Trash2 className="size-4" />
            Clear History
          </button>
        )}
      </div>

      <div className="flex items-center gap-3 rounded-xl border bg-card p-3">
        <Search className="size-5 text-muted-foreground" />
        <input
          value={search}
          onChange={(event) => setSearch(event.target.value)}
          placeholder="Search previous research..."
          aria-label="Search research history"
          className="w-full bg-transparent text-sm outline-none"
        />
      </div>

      {error && <p role="alert" className="text-sm text-destructive">{error}</p>}

      <p className="text-xs text-muted-foreground">
        {items.length} saved sessions · Stored on this browser
      </p>

      {filtered.length === 0 && (
        <div className="rounded-xl border bg-card py-16 text-center">
          <History className="mx-auto mb-4 size-10 text-muted-foreground" />
          <h2 className="font-medium">
            {items.length === 0 ? "No research history yet" : "No matching research"}
          </h2>
          <p className="mt-2 text-sm text-muted-foreground">
            {items.length === 0 ? "Your validated research will appear here." : "Try another search."}
          </p>
        </div>
      )}

      <div className="space-y-3">
        {filtered.map((item) => (
          <article
            key={item.id}
            className="flex items-center gap-4 rounded-xl border bg-card p-4"
          >
            <MessageSquare className="size-5 shrink-0 text-primary" />

            <button
              onClick={() => setSelected(item)}
              className="min-w-0 flex-1 text-left"
            >
              <p className="break-words text-sm font-medium">
                {item.question}
              </p>
              <p className="mt-2 text-xs text-muted-foreground">
                {new Date(item.created_at).toLocaleString()}
              </p>
              <p className="mt-1 text-xs text-primary">
                View Research
              </p>
            </button>

            <button
              aria-label="Delete research"
              onClick={() => {
                if (deleteResearch(item.id)) refresh();
                else setError("Unable to delete research.");
              }}
              className="rounded-lg p-2 text-muted-foreground hover:bg-destructive/10 hover:text-destructive"
            >
              <Trash2 className="size-4" />
            </button>
          </article>
        ))}
      </div>
    </div>
  );
}
