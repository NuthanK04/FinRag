import type {
  AgentRequest,
  AgentResponse,
} from "@/types/agent";

export async function askAgent(
  request: AgentRequest
): Promise<AgentResponse> {
  const response = await fetch("/api/agent/ask", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(request),
  });

  if (!response.ok) {
    throw new Error(`Agent API error: ${response.status}`);
  }

  return response.json();
}
