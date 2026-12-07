import { comparisonMetrics, comparisonRatios } from "@/lib/comparison-config";
import { formatFinancial, metricLabel } from "@/lib/financial-format";
import { getDocumentUrl } from "@/lib/document-utils";
import type { CompanyFinancialSummary } from "@/types/financial";

export function ComparisonTable({
  companies,
  ratios = false,
}: {
  companies: CompanyFinancialSummary[];
  ratios?: boolean;
}) {
  const rows = ratios
    ? comparisonRatios
    : comparisonMetrics.map((item) => item.value);

  return (
    <section className="overflow-hidden rounded-xl border bg-card">
      <div className="border-b p-5">
        <h2 className="font-semibold">
          {ratios ? "Financial Ratio Comparison" : "Financial Statement Comparison"}
        </h2>
        <p className="mt-1 text-xs text-muted-foreground">
          Consolidated financial data with source evidence
        </p>
      </div>

      <div className="overflow-x-auto">
        <table className="w-full text-sm">
          <thead className="bg-muted/50">
            <tr>
              <th className="min-w-44 p-4 text-left">Metric</th>
              {companies.map((company) => (
                <th key={company.company} className="min-w-36 p-4 text-right">
                  {company.company}
                </th>
              ))}
            </tr>
          </thead>

          <tbody>
            {rows.map((metric) => (
              <tr key={metric} className="border-t">
                <td className="p-4 font-medium">
                  {metricLabel(metric)}
                </td>

                {companies.map((company) => {
                  const financial = company.metrics.find(
                    (item) => item.metric === metric
                  );

                  const calculation = company.ratios.find(
                    (item) => item.name === metric
                  );

                  const value = ratios
                    ? calculation?.status === "available" ? calculation.value : null
                    : financial?.value ?? null;

                  const unit = ratios
                    ? calculation?.unit ?? ""
                    : financial?.unit ?? "";

                  const sources = ratios
                    ? calculation?.sources ?? []
                    : financial ? [financial] : [];

                  return (
                    <td key={company.company} className="p-4 text-right align-top">
                      <p className="whitespace-nowrap font-medium">
                        {formatFinancial(value, unit)}
                      </p>

                      {ratios && calculation?.status === "unavailable" && (
                        <p className="mt-1 text-xs text-muted-foreground">
                          {calculation.reason}
                        </p>
                      )}

                      {sources.length > 0 && (
                        <details className="mt-2 text-xs">
                          <summary className="cursor-pointer text-primary">
                            Evidence
                          </summary>

                          <div className="mt-2 space-y-2">
                            {sources.map((source, index) => (
                              <a
                                key={index}
                                href={getDocumentUrl(source.source, source.page)}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="block text-primary hover:underline"
                              >
                                {metricLabel(source.metric)} · FY {source.financial_year} · Page {source.page}
                              </a>
                            ))}
                          </div>
                        </details>
                      )}
                    </td>
                  );
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
