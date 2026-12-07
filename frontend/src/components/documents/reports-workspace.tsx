"use client";

import { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { FileText, Search, ExternalLink } from "lucide-react";
import type { AnnualReport, DocumentListResponse } from "@/types/document";
import { PDFViewer } from "./pdf-viewer";
import { getDocumentUrl } from "@/lib/document-utils";

export function ReportsWorkspace() {
  const [search, setSearch] = useState("");
  const [selected, setSelected] = useState<AnnualReport | null>(null);

  const { data, isPending, isError, refetch } = useQuery({
    queryKey: ["annual-reports"],
    queryFn: async (): Promise<DocumentListResponse> => {
      const response = await fetch("/api/documents");

      if (!response.ok) {
        throw new Error("Unable to load annual reports");
      }

      return response.json();
    },
  });

  const reports = (data?.documents ?? []).filter((report) =>
    `${report.company} ${report.financial_year}`
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  return (
    <div className="mx-auto max-w-7xl space-y-6 p-4 md:p-8">
      <div>
        <h1 className="text-2xl font-semibold tracking-tight">
          Annual Reports
        </h1>
        <p className="mt-1 text-sm text-muted-foreground">
          Explore original financial documents and company disclosures.
        </p>
      </div>

      <div className="flex items-center gap-3 rounded-xl border bg-card px-4 py-3">
        <Search className="size-5 text-muted-foreground" />
        <input
          value={search}
          onChange={(event) => setSearch(event.target.value)}
          placeholder="Search by company or financial year..."
          aria-label="Search annual reports"
          className="w-full bg-transparent text-sm outline-none"
        />
      </div>

      {isPending && (
        <p className="py-10 text-center text-sm text-muted-foreground">
          Loading annual reports...
        </p>
      )}

      {isError && (
        <div className="rounded-xl border p-5">
          <p>Unable to load annual reports.</p>
          <button
            onClick={() => refetch()}
            className="mt-3 rounded-lg border px-4 py-2 text-sm"
          >
            Try again
          </button>
        </div>
      )}

      {data && reports.length === 0 && (
        <p className="py-10 text-center text-sm text-muted-foreground">
          No matching reports found.
        </p>
      )}

      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
        {reports.map((report) => (
          <article
            key={report.filename}
            className="rounded-xl border bg-card p-5"
          >
            <div className="flex items-center gap-3">
              <div className="rounded-xl bg-primary/10 p-3">
                <FileText className="size-6 text-primary" />
              </div>
              <div>
                <h2 className="font-semibold">{report.company}</h2>
                <p className="text-xs text-muted-foreground">
                  FY {report.financial_year}
                </p>
              </div>
            </div>

            <div className="my-5 text-sm text-muted-foreground">
              <p>{report.page_count} pages</p>
              <p>{(report.size_bytes / 1000000).toFixed(1)} MB</p>
            </div>

            <div className="flex gap-2">
              <button
                onClick={() => setSelected(report)}
                className="flex-1 rounded-lg bg-primary px-3 py-2 text-sm font-medium text-primary-foreground hover:opacity-90"
              >
                View Report
              </button>

              <a
                href={getDocumentUrl(report.filename)}
                target="_blank"
                rel="noopener noreferrer"
                aria-label={`Open ${report.company} report in new tab`}
                className="rounded-lg border p-2 hover:bg-accent"
              >
                <ExternalLink className="size-5" />
              </a>
            </div>
          </article>
        ))}
      </div>

      {selected && (
        <div className="space-y-3">
          <div className="flex items-center justify-between">
            <h2 className="font-semibold">Document Preview</h2>
            <button
              onClick={() => setSelected(null)}
              className="rounded-lg border px-3 py-2 text-sm"
            >
              Close Preview
            </button>
          </div>

          <PDFViewer
            filename={selected.filename}
            company={selected.company}
            financialYear={selected.financial_year}
          />
        </div>
      )}
    </div>
  );
}
