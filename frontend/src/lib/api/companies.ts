import type {
  CompanyInfo,
  CompanyName,
  CompanyFinancialSummary,
} from "@/types/financial";

async function fetchFinancial<T>(endpoint: string): Promise<T> {
  const response = await fetch(`/api/financial/${endpoint}`);

  if (!response.ok) {
    throw new Error(`Financial API error: ${response.status}`);
  }

  return response.json();
}

export function getCompanies(): Promise<CompanyInfo[]> {
  return fetchFinancial<CompanyInfo[]>("companies");
}

export function getCompanySummary(
  company: CompanyName,
  financialYear: string
): Promise<CompanyFinancialSummary> {
  const params = new URLSearchParams({
    company,
    financial_year: financialYear,
    statement_type: "consolidated",
  });

  return fetchFinancial<CompanyFinancialSummary>(
    `summary?${params.toString()}`
  );
}


export function getCompanyGrowth(
  company: CompanyName,
  financialYear: string
): Promise<import("@/types/financial").FinancialCalculation[]> {
  const params = new URLSearchParams({
    company,
    financial_year: financialYear,
    statement_type: "consolidated",
  });

  return fetchFinancial(`growth?${params.toString()}`);
}

export function getCompanyHistory(
  company: CompanyName,
  metric: string
): Promise<import("@/types/financial").FinancialMetric[]> {
  const params = new URLSearchParams({
    company,
    metric,
    statement_type: "consolidated",
  });

  return fetchFinancial(`history?${params.toString()}`);
}
