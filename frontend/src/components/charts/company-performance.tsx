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

import {
  formatNumber,
  type CompanyPerformance,
} from "@/lib/financial-utils";

type Metric = "revenue" | "profit" | "margin";

const options: { key: Metric; label: string }[] = [
  { key: "revenue", label: "Revenue" },
  { key: "profit", label: "Net Profit" },
  { key: "margin", label: "Profit Margin" },
];

export function CompanyPerformanceChart({
  data,
}: {
  data: CompanyPerformance[];
}) {
  const [metric, setMetric] = useState<Metric>("revenue");

  return (
    <section className="rounded-xl border bg-card p-5 md:p-6">
      <div className="mb-6 flex flex-wrap items-center justify-between gap-4">
        <div>
          <h2 className="text-lg font-semibold">
            Company Performance
          </h2>
          <p className="mt-1 text-sm text-muted-foreground">
            FY 2024-25 · Consolidated · {metric === "margin" ? "%" : "INR crore"}
          </p>
        </div>

        <div className="flex flex-wrap gap-1 rounded-lg border bg-muted p-1">
          {options.map((option) => (
            <button
              key={option.key}
              type="button"
              aria-pressed={metric === option.key}
              onClick={() => setMetric(option.key)}
              className={`rounded-md px-3 py-2 text-xs font-medium transition-colors ${
                metric === option.key
                  ? "bg-card text-foreground shadow-sm"
                  : "text-muted-foreground hover:text-foreground"
              }`}
            >
              {option.label}
            </button>
          ))}
        </div>
      </div>

      <div className="h-[340px] w-full min-w-0">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={data} margin={{ top: 10, right: 15, left: 10, bottom: 10 }}>
            <CartesianGrid
              vertical={false}
              stroke="var(--border)"
              strokeDasharray="3 3"
            />

            <XAxis
              dataKey="company"
              axisLine={false}
              tickLine={false}
              tick={{ fill: "var(--muted-foreground)", fontSize: 12 }}
            />

            <YAxis
              axisLine={false}
              tickLine={false}
              tick={{ fill: "var(--muted-foreground)", fontSize: 12 }}
              tickFormatter={(value) =>
                metric === "margin"
                  ? `${value}%`
                  : new Intl.NumberFormat("en-IN", {
                      notation: "compact",
                    }).format(value)
              }
            />

            <Tooltip
              cursor={{ fill: "var(--muted)" }}
              contentStyle={{
                background: "var(--popover)",
                border: "1px solid var(--border)",
                borderRadius: "10px",
                color: "var(--foreground)",
              }}
              formatter={(value) =>
                typeof value === "number"
                  ? metric === "margin"
                    ? `${formatNumber(value)}%`
                    : `₹${formatNumber(value)} crore`
                  : "N/A"
              }
            />

            <Bar
              dataKey={metric}
              name={options.find((option) => option.key === metric)?.label}
              fill="var(--chart-1)"
              radius={[6, 6, 0, 0]}
              maxBarSize={70}
            />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </section>
  );
}
