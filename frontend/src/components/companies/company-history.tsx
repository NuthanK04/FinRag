"use client";

import { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";
import { getCompanyHistory } from "@/lib/api/companies";
import { formatFinancial, metricLabel } from "@/lib/financial-format";
import { CompanyMetrics } from "./company-metrics";
import type { CompanyName } from "@/types/financial";

const metrics = [
  "revenue",
  "net_profit",
  "total_assets",
  "total_equity",
  "operating_cash_flow",
];

export function CompanyHistory({ company }: { company: CompanyName }) {
  const [metric, setMetric] = useState("revenue");

  const { data, isPending, isError } = useQuery({
    queryKey: ["company-history", company, metric],
    queryFn: () => getCompanyHistory(company, metric),
  });

  const chartData = (data ?? []).map((item) => ({
    year: item.financial_year,
    value: Number(item.value),
  }));

  return (
    <div className="space-y-5">
      <section className="rounded-xl border bg-card p-5">
        <div className="mb-6 flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="font-semibold">Historical Performance</h2>
            <p className="text-xs text-muted-foreground">
              Verified financial years · INR crore
            </p>
          </div>

          <select
            value={metric}
            onChange={(event) => setMetric(event.target.value)}
            aria-label="Historical financial metric"
            className="rounded-lg border bg-background px-3 py-2 text-sm"
          >
            {metrics.map((item) => (
              <option key={item} value={item}>
                {metricLabel(item)}
              </option>
            ))}
          </select>
        </div>

        {isPending && <p>Loading historical data...</p>}
        {isError && <p>Historical data unavailable.</p>}
        {data && data.length === 0 && <p>No verified records available.</p>}

        {chartData.length > 0 && (
          <div className="h-72 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" opacity={0.15} />
                <XAxis dataKey="year" />
                <YAxis width={75} />
                <Tooltip
                  formatter={(value) => formatFinancial(Number(value), "crore")}
                  contentStyle={{
                    background: "var(--card)",
                    color: "var(--card-foreground)",
                    border: "1px solid var(--border)",
                    borderRadius: 10,
                  }}
                />
                <Bar
                  dataKey="value"
                  name={metricLabel(metric)}
                  fill="#6366f1"
                  radius={[6, 6, 0, 0]}
                />
              </BarChart>
            </ResponsiveContainer>
          </div>
        )}
      </section>

      {data && <CompanyMetrics metrics={data} />}
    </div>
  );
}
