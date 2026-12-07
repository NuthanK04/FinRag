"use client";

import { useQuery } from "@tanstack/react-query";
import { getCompanies, getCompanySummary } from "@/lib/api/companies";
import type { CompanyName } from "@/types/financial";

export function useCompanies() {
  return useQuery({
    queryKey: ["companies"],
    queryFn: getCompanies,
    staleTime: 300000,
  });
}

export function useCompanySummary(
  company: CompanyName,
  financialYear: string
) {
  return useQuery({
    queryKey: ["company-summary", company, financialYear],
    queryFn: () => getCompanySummary(company, financialYear),
    enabled: Boolean(company && financialYear),
    staleTime: 300000,
  });
}
