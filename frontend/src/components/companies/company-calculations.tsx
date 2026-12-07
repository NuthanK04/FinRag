import type { FinancialCalculation } from "@/types/financial";
import { formatFinancial, metricLabel } from "@/lib/financial-format";
import { getDocumentUrl } from "@/lib/document-utils";

export function CompanyCalculations({
  calculations,
}: {
  calculations: FinancialCalculation[];
}) {
  return (
    <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
      {calculations.map((calculation) => (
        <article
          key={calculation.name}
          className="rounded-xl border bg-card p-5"
        >
          <p className="text-sm text-muted-foreground">
            {metricLabel(calculation.name)}
          </p>

          <h3 className="mt-3 text-2xl font-semibold">
            {formatFinancial(calculation.value, calculation.unit)}
          </h3>

          {calculation.status === "unavailable" && (
            <p className="mt-3 text-xs text-muted-foreground">
              {calculation.reason}
            </p>
          )}

          <details className="mt-4 border-t pt-3">
            <summary className="cursor-pointer text-xs text-muted-foreground">
              Formula and evidence
            </summary>

            <p className="mt-3 text-xs">
              {calculation.formula}
            </p>

            <div className="mt-3 space-y-2">
              {calculation.sources.map((source, index) => (
                <a
                  key={index}
                  href={getDocumentUrl(source.source, source.page)}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="block text-xs text-primary hover:underline"
                >
                  {metricLabel(source.metric)} · FY {source.financial_year} · Page {source.page}
                </a>
              ))}
            </div>
          </details>
        </article>
      ))}
    </div>
  );
}
