import type { AgentResponse } from "@/types/agent";
import type { ResearchHistoryItem } from "@/types/history";

const STORAGE_KEY = "finrag-research-history";
const MAX_HISTORY = 50;

export function getResearchHistory(): ResearchHistoryItem[] {
  if (typeof window === "undefined") return [];

  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    const parsed = raw ? JSON.parse(raw) : [];

    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

function persistHistory(items: ResearchHistoryItem[]): boolean {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(items));
    return true;
  } catch {
    return false;
  }
}

export function saveResearch(result: AgentResponse): boolean {
  if (typeof window === "undefined") return false;

  if (!result.validation_passed || !result.response_valid) {
    return false;
  }

  const history = getResearchHistory();

  const item: ResearchHistoryItem = {
    id: result.request_id,
    question: result.question,
    created_at: new Date().toISOString(),
    result,
  };

  const updated = [
    item,
    ...history.filter((entry) => entry.id !== item.id),
  ].slice(0, MAX_HISTORY);

  return persistHistory(updated);
}

export function deleteResearch(id: string): boolean {
  return persistHistory(
    getResearchHistory().filter((item) => item.id !== id)
  );
}

export function clearResearchHistory(): boolean {
  return persistHistory([]);
}
