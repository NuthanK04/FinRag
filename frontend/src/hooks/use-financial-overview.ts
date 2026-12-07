"use client";

import { useQuery } from "@tanstack/react-query";
import { compareCompanies } from "@/lib/api/financial";
import type { CompanyName } from "@/types/financial";

const COMPANIES: CompanyName[] = [
  "TCS",
  "Infosys",
  "HCLTech",
  "Wipro",
  "Tech Mahindra",
];

export function useFinancialOverview() {
  return useQuery({
    queryKey: ["financial-overview", "2024-25"],
    queryFn: () =>
      compareCompanies({
        companies: COMPANIES,
        financial_year: "2024-25",
        statement_type: "consolidated",
        metrics: ["revenue", "net_profit"],
      }),
  });
}
