import type { CompanyFinancialSummary } from "@/types/financial";

export function formatNumber(value: number | null) {
  if (value === null || !Number.isFinite(value)) return "N/A";

  return new Intl.NumberFormat("en-IN", {
    maximumFractionDigits: 2,
  }).format(value);
}

export function getCompanyPerformance(
  companies: CompanyFinancialSummary[]
) {
  return companies.map((company) => {
    const getMetric = (name: string) => {
      const metric = company.metrics.find(
        (item) =>
          item.metric === name &&
          item.verified &&
          item.currency === "INR" &&
          item.unit === "crore"
      );

      if (!metric || !metric.value.trim()) return null;

      const value = Number(metric.value);
      return Number.isFinite(value) ? value : null;
    };

    const margin = company.ratios.find(
      (ratio) =>
        ratio.name === "net_profit_margin" &&
        ratio.status === "available"
    );

    return {
      company: company.company,
      revenue: getMetric("revenue"),
      profit: getMetric("net_profit"),
      margin: margin?.value ?? null,
      source: company.metrics.find(
        (metric) => metric.metric === "revenue"
      ),
    };
  });
}

export type CompanyPerformance = ReturnType<
  typeof getCompanyPerformance
>[number];
