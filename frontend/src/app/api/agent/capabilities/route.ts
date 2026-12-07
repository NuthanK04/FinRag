import { backendFetch } from "@/lib/server/backend-fetch";
import { NextResponse } from "next/server";

export async function GET() {
  try {
    const base = process.env.FINRAG_API_URL ?? "http://127.0.0.1:8000";

    const response = await backendFetch(`${base}/api/v1/agent/capabilities`, {
      cache: "no-store",
      signal: AbortSignal.timeout(10000),
    });

    return NextResponse.json(await response.json(), {
      status: response.status,
    });
  } catch {
    return NextResponse.json(
      { detail: "Backend service unavailable" },
      { status: 502 }
    );
  }
}
