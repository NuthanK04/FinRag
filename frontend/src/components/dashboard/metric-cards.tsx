import {
  Building2,
  IndianRupee,
  TrendingUp,
  Database,
} from "lucide-react";

import { formatNumber } from "@/lib/financial-utils";

export function MetricCards({
  companies,
  revenue,
  profit,
  verifiedRecords,
}: {
  companies: number;
  revenue: number | null;
  profit: number | null;
  verifiedRecords: number | null;
}) {
  const metrics = [
    {
      label: "Companies Covered",
      value: formatNumber(companies),
      description: "Indian IT sector",
      icon: Building2,
    },
    {
      label: "Combined Revenue",
      value: revenue === null ? "N/A" : `₹${formatNumber(revenue)}`,
      description: "FY 2024-25 · Crore",
      icon: IndianRupee,
    },
    {
      label: "Combined Net Profit",
      value: profit === null ? "N/A" : `₹${formatNumber(profit)}`,
      description: "FY 2024-25 · Crore",
      icon: TrendingUp,
    },
    {
      label: "Verified Records",
      value: formatNumber(verifiedRecords),
      description: "Financial database",
      icon: Database,
    },
  ];

  return (
    <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
      {metrics.map(({ label, value, description, icon: Icon }) => (
        <div key={label} className="rounded-xl border bg-card p-5">
          <div className="flex items-center justify-between gap-2">
            <p className="text-sm font-medium text-muted-foreground">
              {label}
            </p>
            <Icon className="size-4 shrink-0 text-primary" />
          </div>

          <p className="mt-4 text-2xl font-semibold tracking-tight tabular-nums">
            {value}
          </p>

          <p className="mt-2 text-xs text-muted-foreground">
            {description}
          </p>
        </div>
      ))}
    </div>
  );
}
