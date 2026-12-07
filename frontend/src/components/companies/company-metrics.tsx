import type { FinancialMetric } from "@/types/financial";
import { formatFinancial, metricLabel } from "@/lib/financial-format";
import { getDocumentUrl } from "@/lib/document-utils";
import { ExternalLink } from "lucide-react";

export function CompanyMetrics({
  metrics,
}: {
  metrics: FinancialMetric[];
}) {
  return (
    <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
      {metrics.map((metric) => (
        <article
          key={`${metric.financial_year}-${metric.metric}-${metric.source}-${metric.page}`}
          className="rounded-xl border bg-card p-5"
        >
          <p className="text-sm text-muted-foreground">
            {metricLabel(metric.metric)} · FY {metric.financial_year}
          </p>

          <h3 className="mt-3 text-2xl font-semibold tracking-tight">
            {formatFinancial(metric.value, metric.unit)}
          </h3>

          <div className="mt-4 flex items-center justify-between gap-2">
            <span className="text-xs text-emerald-600 dark:text-emerald-400">
              {metric.verified ? "Verified source" : "Unverified"}
            </span>

            <a
              href={getDocumentUrl(metric.source, metric.page)}
              target="_blank"
              rel="noopener noreferrer"
              className="flex items-center gap-1 text-xs text-primary"
            >
              Page {metric.page}
              <ExternalLink className="size-3" />
            </a>
          </div>
        </article>
      ))}
    </div>
  );
}
