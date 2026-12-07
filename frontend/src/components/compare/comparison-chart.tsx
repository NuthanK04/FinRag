"use client";

import { useState } from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";
import { comparisonMetrics, comparisonRatios } from "@/lib/comparison-config";
import { formatFinancial, metricLabel } from "@/lib/financial-format";
import type { CompanyFinancialSummary } from "@/types/financial";

export function ComparisonChart({
  companies,
}: {
  companies: CompanyFinancialSummary[];
}) {
  const [metric, setMetric] = useState("revenue");

  const options = [
    ...comparisonMetrics,
    ...comparisonRatios.map((value) => ({
      value,
      label: metricLabel(value),
    })),
  ];

  const records = companies.map((company) => {
    const financial = company.metrics.find((item) => item.metric === metric);
    const ratio = company.ratios.find((item) => item.name === metric);

    return {
      company: company.company,
      value: financial
        ? Number(financial.value)
        : ratio?.status === "available" ? ratio.value : null,
      unit: financial?.unit ?? ratio?.unit,
      currency: financial?.currency ?? "",
    };
  });

  const available = records.filter(
    (item) => item.value !== null && Number.isFinite(item.value)
  );

  const units = new Set(available.map((item) => `${item.currency}:${item.unit}`));
  const unit = available[0]?.unit ?? "";

  return (
    <section className="rounded-xl border bg-card p-5">
      <div className="mb-6 flex flex-wrap items-center justify-between gap-4">
        <div>
          <h2 className="font-semibold">Performance Comparison</h2>
          <p className="text-xs text-muted-foreground">
            Compare verified financial indicators
          </p>
        </div>

        <select
          value={metric}
          onChange={(event) => setMetric(event.target.value)}
          aria-label="Comparison metric"
          className="rounded-lg border bg-background px-3 py-2 text-sm"
        >
          {options.map((item) => (
            <option key={item.value} value={item.value}>
              {item.label}
            </option>
          ))}
        </select>
      </div>

      {available.length === 0 ? (
        <p className="py-10 text-center text-sm text-muted-foreground">
          No verified values available for this metric.
        </p>
      ) : units.size > 1 ? (
        <p className="text-sm text-muted-foreground">
          Values use different units and cannot be plotted together.
        </p>
      ) : (
        <div className="h-80 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={available}>
              <CartesianGrid strokeDasharray="3 3" opacity={0.15} />
              <XAxis dataKey="company" tick={{ fontSize: 11 }} />
              <YAxis width={75} />
              <Tooltip
                formatter={(value) => formatFinancial(Number(value), unit)}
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

      {available.length < companies.length && (
        <p className="mt-4 text-xs text-muted-foreground">
          Companies without available values are excluded from the chart.
        </p>
      )}
    </section>
  );
}
