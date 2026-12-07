export interface BackendHealth {
  status: string;
  service: string;
}

export interface AgentHealth {
  status: string;
  service: string;
  workflow: string;
}

export interface AgentCapabilities {
  agents: string[];
  capabilities: string[];
  companies: string[];
  models: {
    llm: string;
    embedding: string;
  };
}

export interface FinancialHealth {
  status: string;
  companies: number;
  total_records: number;
  verified_records: number;
  unverified_records: number;
  unique_metrics: number;
}
