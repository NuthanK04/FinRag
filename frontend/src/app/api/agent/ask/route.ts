import { NextResponse } from "next/server";
import { proxyBackend } from "@/lib/api/backend";

export async function POST(request: Request) {
  let body;

  try {
    body = await request.json();
  } catch {
    return NextResponse.json(
      { detail: "Invalid JSON request." },
      { status: 400 }
    );
  }

  return proxyBackend(
    "/api/v1/agent/ask",
    {
      method: "POST",
      body: JSON.stringify(body),
    },
    950000
  );
}
