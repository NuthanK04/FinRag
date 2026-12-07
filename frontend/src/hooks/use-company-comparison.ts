"use client";

import { useQuery } from "@tanstack/react-query";
import { compareCompanies } from "@/lib/api/financial";
import type { FinancialComparisonRequest } from "@/types/financial";

export function useCompanyComparison(
  request: FinancialComparisonRequest
) {
  return useQuery({
    queryKey: ["company-comparison", request],
    queryFn: () => compareCompanies(request),
    enabled:
      request.companies.length >= 2 &&
      Boolean(request.financial_year) &&
      request.metrics.length > 0,
    staleTime: 300000,
    retry: false,
  });
}
