"use client";

import { RefreshCw, AlertCircle } from "lucide-react";
import { useFinancialOverview } from "@/hooks/use-financial-overview";
import { useFinancialHealth } from "@/hooks/use-financial-health";
import { getCompanyPerformance } from "@/lib/financial-utils";
import { MetricCards } from "@/components/dashboard/metric-cards";
import { FinancialTable } from "@/components/dashboard/financial-table";
import { CompanyPerformanceChart } from "@/components/charts/company-performance";

export function FinancialDashboard() {
  const overview = useFinancialOverview();
  const health = useFinancialHealth();

  const refresh = () => {
    void overview.refetch();
    void health.refetch();
  };

  const refreshing = overview.isFetching || health.isFetching;

  const performance = getCompanyPerformance(
    overview.data?.companies ?? []
  );

  const total = (metric: "revenue" | "profit") => {
    if (
      performance.length !== 5 ||
      performance.some((company) => company[metric] === null)
    ) {
      return null;
    }

    return performance.reduce(
      (sum, company) => sum + (company[metric] ?? 0),
      0
    );
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <p className="mb-2 text-xs font-semibold tracking-wider text-primary">
            FINANCIAL RESEARCH WORKSPACE
          </p>

          <h1 className="text-3xl font-semibold tracking-tight">
            Financial Intelligence
          </h1>

          <p className="mt-2 text-sm text-muted-foreground">
            Indian IT sector · FY 2024-25 · Consolidated statements
          </p>
        </div>

        <div className="flex items-center gap-3">
          <div className="flex items-center gap-2 rounded-lg border bg-card px-3 py-2 text-xs">
            <span className={`size-2 rounded-full ${
              health.isError
                ? "bg-red-500"
                : health.data?.status === "healthy"
                  ? "bg-emerald-500"
                  : "bg-amber-500"
            }`} />
            {health.isError
              ? "Database unavailable"
              : health.data?.status === "healthy"
                ? "Database connected"
                : "Checking connection"}
          </div>

          <button
            type="button"
            onClick={refresh}
            disabled={refreshing}
            className="flex items-center gap-2 rounded-lg border bg-card px-3 py-2 text-sm hover:bg-accent disabled:opacity-50"
          >
            <RefreshCw className={`size-4 ${
              refreshing ? "animate-spin" : ""
            }`} />
            Refresh
          </button>
        </div>
      </div>

      {overview.isPending ? (
        <div className="space-y-6" role="status" aria-label="Loading financial data">
          <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
            {Array.from({ length: 4 }, (_, index) => (
              <div
                key={index}
                className="h-32 animate-pulse rounded-xl border bg-muted"
              />
            ))}
          </div>
          <div className="h-[420px] animate-pulse rounded-xl border bg-muted" />
        </div>
      ) : overview.isError ? (
        <div className="rounded-xl border bg-card p-8 text-center">
          <AlertCircle className="mx-auto mb-4 size-8 text-destructive" />
          <h2 className="text-lg font-semibold">
            Unable to load financial data
          </h2>
          <p className="mt-2 text-sm text-muted-foreground">
            Check your FastAPI backend and try again.
          </p>
          <button
            type="button"
            onClick={refresh}
            className="mt-4 rounded-lg bg-primary px-4 py-2 text-sm text-primary-foreground"
          >
            Try Again
          </button>
        </div>
      ) : (
        <>
          <MetricCards
            companies={performance.length}
            revenue={total("revenue")}
            profit={total("profit")}
            verifiedRecords={health.isError ? null : health.data?.verified_records ?? null}
          />

          {overview.data.warnings.length > 0 && (
            <div className="rounded-lg border bg-card p-4 text-sm">
              <p className="font-medium">Data limitations</p>
              {overview.data.warnings.map((warning, index) => (
                <p key={index} className="mt-1 text-muted-foreground">
                  {warning}
                </p>
              ))}
            </div>
          )}

          <CompanyPerformanceChart data={performance} />

          <FinancialTable data={performance} />

          <div className="flex flex-wrap justify-between gap-2 text-xs text-muted-foreground">
            <span>Source: Verified annual report financial statements</span>
            <span>
              Last fetched: {new Date(overview.dataUpdatedAt).toLocaleString("en-IN")}
            </span>
          </div>
        </>
      )}
    </div>
  );
}
