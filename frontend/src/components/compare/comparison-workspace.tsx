"use client";

import { useState } from "react";
import { ChartNoAxesCombined, RefreshCw, AlertTriangle } from "lucide-react";
import { useCompanies } from "@/hooks/use-companies";
import { useCompanyComparison } from "@/hooks/use-company-comparison";
import { comparisonMetrics } from "@/lib/comparison-config";
import { ComparisonChart } from "./comparison-chart";
import { ComparisonTable } from "./comparison-table";
import type { CompanyName } from "@/types/financial";

export function ComparisonWorkspace() {
  const [selected, setSelected] = useState<CompanyName[]>([
    "TCS",
    "Infosys",
    "HCLTech",
  ]);

  const [year, setYear] = useState("");

  const companies = useCompanies();

  const selectedCompanies = (companies.data ?? []).filter(
    (item) => selected.includes(item.company)
  );

  const commonYears =
    selectedCompanies.length === selected.length && selectedCompanies.length > 0
      ? selectedCompanies[0].financial_years
          .filter((item) =>
            selectedCompanies.every((company) =>
              company.financial_years.includes(item)
            )
          )
          .sort((a, b) => b.localeCompare(a))
      : [];

  const activeYear = commonYears.includes(year)
    ? year
    : commonYears[0] ?? "";

  const comparison = useCompanyComparison({
    companies: selected,
    financial_year: activeYear,
    statement_type: "consolidated",
    metrics: comparisonMetrics.map((item) => item.value),
  });

  function toggleCompany(company: CompanyName) {
    setSelected((previous) =>
      previous.includes(company)
        ? previous.filter((item) => item !== company)
        : [...previous, company]
    );
  }

  const ready = selected.length >= 2 && Boolean(activeYear);

  return (
    <div className="mx-auto max-w-7xl space-y-6 p-4 md:p-8">
      <div>
        <h1 className="text-2xl font-semibold tracking-tight">
          Company Comparison
        </h1>
        <p className="mt-1 text-sm text-muted-foreground">
          Compare financial performance across leading IT companies.
        </p>
      </div>

      <section className="space-y-5 rounded-xl border bg-card p-5">
        <div className="flex items-center gap-3">
          <ChartNoAxesCombined className="size-5 text-primary" />
          <h2 className="font-semibold">Configure Comparison</h2>
        </div>

        {companies.isPending && <p>Loading companies...</p>}

        {companies.isError && (
          <button onClick={() => companies.refetch()} className="text-sm text-primary">
            Unable to load companies. Retry
          </button>
        )}

        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          {(companies.data ?? []).map((company) => (
            <label
              key={company.company}
              className={`flex cursor-pointer items-center gap-3 rounded-lg border p-4 text-sm ${
                selected.includes(company.company)
                  ? "border-primary bg-primary/5"
                  : "hover:bg-accent"
              }`}
            >
              <input
                type="checkbox"
                checked={selected.includes(company.company)}
                onChange={() => toggleCompany(company.company)}
                className="size-4 accent-indigo-600"
              />
              {company.company}
            </label>
          ))}
        </div>

        <div className="flex flex-wrap items-end gap-4">
          <label className="min-w-48 flex-1 space-y-2 text-sm">
            <span className="text-muted-foreground">Common Financial Year</span>
            <select
              value={activeYear}
              disabled={commonYears.length === 0}
              onChange={(event) => setYear(event.target.value)}
              className="block w-full rounded-lg border bg-background p-3"
            >
              {commonYears.length === 0 && (
                <option value="">No common year</option>
              )}

              {commonYears.map((item) => (
                <option key={item} value={item}>{item}</option>
              ))}
            </select>
          </label>

          <button
            disabled={!ready || comparison.isFetching}
            onClick={() => comparison.refetch()}
            className="flex items-center gap-2 rounded-lg border px-4 py-3 text-sm disabled:opacity-50"
          >
            <RefreshCw className={`size-4 ${comparison.isFetching ? "animate-spin" : ""}`} />
            Refresh
          </button>
        </div>

        <p className="text-xs text-muted-foreground">
          {selected.length} companies selected · Consolidated statements
        </p>
      </section>

      {!ready && (
        <div className="rounded-xl border bg-card p-8 text-center text-sm text-muted-foreground">
          {selected.length < 2
            ? "Select at least two companies to begin comparison."
            : "No shared financial year is available."}
        </div>
      )}

      {ready && comparison.isPending && (
        <p className="py-8 text-center text-sm text-muted-foreground">
          Loading verified financial data...
        </p>
      )}

      {ready && comparison.isError && (
        <button
          onClick={() => comparison.refetch()}
          className="rounded-lg border p-4 text-sm text-destructive"
        >
          Comparison failed. Try again.
        </button>
      )}

      {ready && comparison.data && (
        <>
          {comparison.data.warnings.map((warning, index) => (
            <div key={index} className="flex gap-3 rounded-lg border border-amber-500/30 bg-amber-500/5 p-4 text-sm">
              <AlertTriangle className="size-5 shrink-0 text-amber-500" />
              {warning}
            </div>
          ))}

          <ComparisonChart companies={comparison.data.companies} />

          <ComparisonTable companies={comparison.data.companies} />

          <ComparisonTable companies={comparison.data.companies} ratios />
        </>
      )}

      <p className="text-center text-xs text-muted-foreground">
        Missing financial values are not estimated. All available figures are sourced from annual reports.
      </p>
    </div>
  );
}
