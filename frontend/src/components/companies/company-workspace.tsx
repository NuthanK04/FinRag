"use client";

import { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { Building2, RefreshCw } from "lucide-react";
import { useCompanies, useCompanySummary } from "@/hooks/use-companies";
import { getCompanyGrowth } from "@/lib/api/companies";
import { CompanyMetrics } from "./company-metrics";
import { CompanyCalculations } from "./company-calculations";
import { CompanyHistory } from "./company-history";
import type { CompanyName } from "@/types/financial";

const tabs = [
  "Financials",
  "Ratios",
  "Growth",
  "History",
] as const;

export function CompanyWorkspace() {
  const [company, setCompany] = useState<CompanyName>("TCS");
  const [year, setYear] = useState("");
  const [tab, setTab] = useState<(typeof tabs)[number]>("Financials");

  const companies = useCompanies();

  const selected = companies.data?.find(
    (item) => item.company === company
  );

  const years = selected?.financial_years ?? [];
  const activeYear = years.includes(year) ? year : years[0] ?? "";

  const summary = useCompanySummary(company, activeYear);

  const growth = useQuery({
    queryKey: ["company-growth", company, activeYear],
    queryFn: () => getCompanyGrowth(company, activeYear),
    enabled: Boolean(activeYear) && tab === "Growth",
  });

  return (
    <div className="mx-auto max-w-7xl space-y-6 p-4 md:p-8">
      <div>
        <h1 className="text-2xl font-semibold tracking-tight">
          Company Intelligence
        </h1>
        <p className="mt-1 text-sm text-muted-foreground">
          Explore verified financial performance and company fundamentals.
        </p>
      </div>

      {companies.isPending && <p>Loading companies...</p>}

      {companies.isError && (
        <button onClick={() => companies.refetch()} className="rounded-lg border p-3 text-sm">
          Unable to load companies. Try again.
        </button>
      )}

      <section className="rounded-xl border bg-card p-5">
        <div className="grid gap-4 sm:grid-cols-2">
          <label className="space-y-2 text-sm">
            <span className="text-muted-foreground">Company</span>
            <select
              value={company}
              disabled={!companies.data}
              onChange={(event) => {
                setCompany(event.target.value as CompanyName);
                setYear("");
              }}
              className="block w-full rounded-lg border bg-background p-3"
            >
              {(companies.data ?? []).map((item) => (
                <option key={item.company} value={item.company}>
                  {item.company}
                </option>
              ))}
            </select>
          </label>

          <label className="space-y-2 text-sm">
            <span className="text-muted-foreground">Financial Year</span>
            <select
              value={activeYear}
              disabled={!activeYear}
              onChange={(event) => setYear(event.target.value)}
              className="block w-full rounded-lg border bg-background p-3"
            >
              {years.map((item) => (
                <option key={item} value={item}>{item}</option>
              ))}
            </select>
          </label>
        </div>
      </section>

      {selected && (
        <section className="flex flex-wrap items-center gap-4 rounded-xl border bg-card p-5">
          <div className="rounded-xl bg-primary/10 p-4">
            <Building2 className="size-8 text-primary" />
          </div>

          <div className="flex-1">
            <h2 className="text-xl font-semibold">{company}</h2>
            <p className="text-sm text-muted-foreground">
              FY {activeYear} · Consolidated
            </p>
            <p className="mt-1 text-xs text-muted-foreground">
              {selected.verified_records} verified records across available years
            </p>
          </div>

          <button
            onClick={() => {
              summary.refetch();
              if (tab === "Growth") growth.refetch();
            }}
            disabled={!activeYear || summary.isFetching}
            aria-label="Refresh company data"
            className="rounded-lg border p-3 hover:bg-accent disabled:opacity-50"
          >
            <RefreshCw className={`size-4 ${summary.isFetching ? "animate-spin" : ""}`} />
          </button>
        </section>
      )}

      <div className="flex flex-wrap gap-2 rounded-xl border bg-card p-2">
        {tabs.map((item) => (
          <button
            key={item}
            onClick={() => setTab(item)}
            aria-pressed={tab === item}
            className={`flex-1 rounded-lg px-4 py-3 text-sm font-medium transition-colors ${
              tab === item
                ? "bg-primary text-primary-foreground"
                : "text-muted-foreground hover:bg-accent"
            }`}
          >
            {item}
          </button>
        ))}
      </div>

      {activeYear && (tab === "Financials" || tab === "Ratios") && (
        <>
          {summary.isPending && <p>Loading financial data...</p>}

          {summary.isError && (
            <button onClick={() => summary.refetch()} className="rounded-lg border p-3 text-sm">
              Unable to load financial data. Try again.
            </button>
          )}

          {summary.data && tab === "Financials" && (
            <CompanyMetrics metrics={summary.data.metrics} />
          )}

          {summary.data && tab === "Ratios" && (
            <CompanyCalculations calculations={summary.data.ratios} />
          )}
        </>
      )}

      {tab === "Growth" && activeYear && (
        <>
          {growth.isPending && <p>Loading growth analysis...</p>}

          {growth.isError && (
            <button onClick={() => growth.refetch()} className="rounded-lg border p-3 text-sm">
              Unable to load growth analysis. Try again.
            </button>
          )}

          {growth.data && (
            <CompanyCalculations calculations={growth.data} />
          )}
        </>
      )}

      {tab === "History" && selected && (
        <CompanyHistory key={company} company={company} />
      )}

      <p className="text-center text-xs text-muted-foreground">
        Financial information is sourced from annual reports for research and educational purposes.
      </p>
    </div>
  );
}
