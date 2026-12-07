import { backendFetch } from "@/lib/server/backend-fetch";
import "server-only";
import { NextResponse } from "next/server";

const API_URL =
  process.env.FINRAG_API_URL || "http://127.0.0.1:8000";

export async function proxyBackend(
  endpoint: string,
  options: RequestInit = {},
  timeout = 30000
) {
  try {
    const response = await backendFetch(`${API_URL}${endpoint}`, {
      ...options,
      headers: {
        "Content-Type": "application/json",
      },
      cache: "no-store",
      signal: AbortSignal.timeout(timeout),
    });

    const data = await response.json();

    return NextResponse.json(data, {
      status: response.status,
    });
  } catch (error) {
    console.error("FinRAG backend error:", error);

    const timedOut =
      error instanceof Error && error.name === "TimeoutError";

    return NextResponse.json(
      {
        detail: timedOut
          ? "Backend request timed out."
          : "Unable to connect to the FinRAG backend.",
      },
      { status: timedOut ? 504 : 502 }
    );
  }
}
