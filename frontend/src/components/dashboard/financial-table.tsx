import {
  formatNumber,
  type CompanyPerformance,
} from "@/lib/financial-utils";

export function FinancialTable({
  data,
}: {
  data: CompanyPerformance[];
}) {
  return (
    <section className="overflow-hidden rounded-xl border bg-card">
      <div className="border-b p-5">
        <h2 className="text-lg font-semibold">Financial Overview</h2>
        <p className="mt-1 text-sm text-muted-foreground">
          Verified annual report data · FY 2024-25
        </p>
      </div>

      <div className="overflow-x-auto">
        <table className="w-full text-sm">
          <thead className="bg-muted/50 text-muted-foreground">
            <tr>
              <th className="p-4 text-left font-medium">Company</th>
              <th className="p-4 text-right font-medium">Revenue (₹ Cr)</th>
              <th className="p-4 text-right font-medium">Net Profit (₹ Cr)</th>
              <th className="p-4 text-right font-medium">Margin</th>
              <th className="p-4 text-left font-medium">Source</th>
            </tr>
          </thead>

          <tbody>
            {data.map((company) => (
              <tr key={company.company} className="border-t hover:bg-muted/30">
                <td className="whitespace-nowrap p-4 font-medium">
                  {company.company}
                </td>
                <td className="p-4 text-right tabular-nums">
                  {formatNumber(company.revenue)}
                </td>
                <td className="p-4 text-right tabular-nums">
                  {formatNumber(company.profit)}
                </td>
                <td className="p-4 text-right tabular-nums">
                  {company.margin === null
                    ? "N/A"
                    : `${formatNumber(company.margin)}%`}
                </td>
                <td className="p-4 text-xs text-muted-foreground">
                  {company.source ? (
                    <span title={company.source.source}>
                      Annual Report · PDF p. {company.source.page}
                    </span>
                  ) : "Unavailable"}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
