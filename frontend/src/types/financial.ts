export type CompanyName =
  | "TCS"
  | "Infosys"
  | "HCLTech"
  | "Wipro"
  | "Tech Mahindra";

export type StatementType = "consolidated" | "standalone";

export interface FinancialSource {
  company: CompanyName;
  financial_year: string;
  metric: string;
  value: string;
  currency: string;
  unit: string;
  source: string;
  page: number;
}

export interface FinancialMetric extends FinancialSource {
  statement_type: StatementType;
  evidence: string;
  verified: boolean;
}

export interface FinancialCalculation {
  name: string;
  value: number | null;
  unit: string;
  formula: string;
  status: "available" | "unavailable";
  reason: string | null;
  sources: FinancialSource[];
}

export interface CompanyFinancialSummary {
  company: CompanyName;
  financial_year: string;
  statement_type: StatementType;
  metrics: FinancialMetric[];
  ratios: FinancialCalculation[];
}

export interface FinancialComparisonRequest {
  companies: CompanyName[];
  financial_year: string;
  statement_type: StatementType;
  metrics: string[];
}

export interface FinancialComparisonResponse {
  financial_year: string;
  statement_type: StatementType;
  companies: CompanyFinancialSummary[];
  warnings: string[];
}


export interface CompanyInfo {
  company: CompanyName;
  financial_years: string[];
  statement_types: StatementType[];
  verified_records: number;
}
