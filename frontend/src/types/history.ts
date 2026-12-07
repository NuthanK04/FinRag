import type { AgentResponse } from "@/types/agent";

export interface ResearchHistoryItem {
  id: string;
  question: string;
  created_at: string;
  result: AgentResponse;
}
