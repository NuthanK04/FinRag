import type {
  BackendHealth,
  AgentHealth,
  AgentCapabilities,
  FinancialHealth,
} from "@/types/developer";
import type { DocumentListResponse } from "@/types/document";

async function fetchStatus<T>(endpoint: string): Promise<T> {
  const response = await fetch(endpoint, {
    cache: "no-store",
    signal: AbortSignal.timeout(15000),
  });

  if (!response.ok) {
    throw new Error(`Service returned HTTP ${response.status}`);
  }

  return response.json();
}

export const developerApi = {
  backend: () =>
    fetchStatus<BackendHealth>("/api/system/health"),

  agent: () =>
    fetchStatus<AgentHealth>("/api/agent/health"),

  capabilities: () =>
    fetchStatus<AgentCapabilities>("/api/agent/capabilities"),

  financial: () =>
    fetchStatus<FinancialHealth>("/api/financial/health"),

  documents: () =>
    fetchStatus<DocumentListResponse>("/api/documents"),
};
