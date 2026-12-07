import { backendFetch } from "@/lib/server/backend-fetch";
import { NextResponse } from "next/server";

export async function financialProxy(
  request: Request,
  endpoint: string
) {
  try {
    const base = process.env.FINRAG_API_URL ?? "http://127.0.0.1:8000";
    const query = new URL(request.url).search;

    const response = await backendFetch(
      `${base}/api/v1/financial/${endpoint}${query}`,
      { cache: "no-store" }
    );

    return NextResponse.json(await response.json(), {
      status: response.status,
    });
  } catch {
    return NextResponse.json(
      { detail: "Financial service unavailable" },
      { status: 502 }
    );
  }
}
