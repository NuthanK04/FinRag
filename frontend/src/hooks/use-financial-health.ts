"use client";

import { useQuery } from "@tanstack/react-query";

export interface FinancialHealth {
  status: string;
  companies: number;
  total_records: number;
  verified_records: number;
  unverified_records: number;
  unique_metrics: number;
}

export function useFinancialHealth() {
  return useQuery({
    queryKey: ["financial-health"],
    queryFn: async (): Promise<FinancialHealth> => {
      const response = await fetch("/api/financial/health");

      if (!response.ok) {
        throw new Error("Unable to retrieve financial health.");
      }

      return response.json();
    },
    refetchInterval: 60000,
  });
}
