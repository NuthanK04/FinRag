export interface AgentRequest {
  question: string;
}

export interface AgentSource {
  source_id: string;
  company: string;
  financial_year: string;
  source: string;
  page: number;
  metric?: string | null;
  chunk_id?: string | null;
  score?: number | null;
  retrieval_methods: string[];
}

export interface AgentExecutionTrace {
  agent: string;
  status: string;
  duration_ms: number;
  result_count?: number | null;
  validation_passed?: boolean | null;
  response_valid?: boolean | null;
  llm_used?: boolean | null;
  retries?: number | null;
}

export interface AgentResponse {
  request_id: string;
  question: string;
  answer: string;
  status: string;
  intent?: string | null;
  statement_type?: string | null;
  companies: string[];
  financial_years: string[];
  selected_agents: string[];
  completed_agents: string[];
  financial_results: Record<string, unknown>[];
  sources: AgentSource[];
  execution_trace: AgentExecutionTrace[];
  warnings: string[];
  validation_passed: boolean;
  response_valid: boolean;
  duration_ms: number;
}
