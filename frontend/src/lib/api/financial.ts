import type {
  FinancialComparisonRequest,
  FinancialComparisonResponse,
} from "@/types/financial";

export async function compareCompanies(
  request: FinancialComparisonRequest
): Promise<FinancialComparisonResponse> {
  const response = await fetch("/api/financial/compare", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(request),
  });

  if (!response.ok) {
    throw new Error(`Financial API error: ${response.status}`);
  }

  return response.json();
}
