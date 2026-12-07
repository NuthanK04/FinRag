"use client";

import { useState } from "react";
import {
  Sparkles,
  ArrowUp,
  LoaderCircle,
  ChartNoAxesCombined,
  ShieldCheck,
  Calculator,
  FileText,
} from "lucide-react";

const suggestions = [
  {
    label: "Compare Companies",
    question: "Compare revenue and net profit of TCS and Infosys for FY 2024-25.",
    icon: ChartNoAxesCombined,
  },
  {
    label: "Analyze Business Risks",
    question: "What risks did Infosys report for FY 2024-25?",
    icon: ShieldCheck,
  },
  {
    label: "Calculate Financial Ratios",
    question: "Calculate the net profit margin of Infosys for FY 2024-25.",
    icon: Calculator,
  },
  {
    label: "Research Annual Reports",
    question: "Explain the AI strategy of Infosys for FY 2024-25.",
    icon: FileText,
  },
];

export function ResearchInput({
  onSubmit,
  loading,
}: {
  onSubmit: (question: string) => void;
  loading: boolean;
}) {
  const [question, setQuestion] = useState("");

  function submit() {
    const value = question.trim();
    if (value.length >= 3 && !loading) {
      onSubmit(value);
    }
  }

  return (
    <div className="space-y-5">
      <form
        onSubmit={(event) => {
          event.preventDefault();
          submit();
        }}
        className="rounded-xl border bg-card p-5"
      >
        <div className="mb-4 flex items-center gap-2">
          <Sparkles className="size-5 text-primary" />
          <span className="font-medium">Ask FinRAG</span>
        </div>

        <textarea
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          placeholder="Ask about financial performance, company strategies, ratios or business risks..."
          maxLength={4000}
          disabled={loading}
          className="min-h-32 w-full resize-y bg-transparent text-sm outline-none placeholder:text-muted-foreground"
        />

        <div className="flex items-center justify-between gap-3 border-t pt-4">
          <span className="text-xs text-muted-foreground">
            Multi-agent research · {question.length}/4000
          </span>

          <button
            type="submit"
            disabled={loading || question.trim().length < 3}
            className="flex items-center gap-2 rounded-lg bg-primary px-4 py-2.5 text-sm font-medium text-primary-foreground disabled:opacity-50"
          >
            {loading ? (
              <LoaderCircle className="size-4 animate-spin" />
            ) : (
              <ArrowUp className="size-4" />
            )}
            {loading ? "Researching..." : "Run Research"}
          </button>
        </div>
      </form>

      <div className="grid gap-3 sm:grid-cols-2">
        {suggestions.map(({ label, question, icon: Icon }) => (
          <button
            key={label}
            type="button"
            disabled={loading}
            onClick={() => setQuestion(question)}
            className="flex items-start gap-3 rounded-xl border bg-card p-4 text-left transition-colors hover:bg-accent disabled:opacity-50"
          >
            <Icon className="mt-1 size-5 shrink-0 text-primary" />
            <div>
              <p className="text-sm font-medium">{label}</p>
              <p className="mt-1 text-xs leading-relaxed text-muted-foreground">
                {question}
              </p>
            </div>
          </button>
        ))}
      </div>
    </div>
  );
}
