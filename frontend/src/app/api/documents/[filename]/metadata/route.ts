import { backendFetch } from "@/lib/server/backend-fetch";
import { NextResponse } from "next/server";

export async function GET(
  request: Request,
  { params }: { params: Promise<{ filename: string }> }
) {
  try {
    const { filename } = await params;
    const base = process.env.FINRAG_API_URL ?? "http://127.0.0.1:8000";

    const response = await backendFetch(
      `${base}/api/v1/documents/${encodeURIComponent(filename)}/metadata`,
      { cache: "no-store" }
    );

    return NextResponse.json(await response.json(), {
      status: response.status,
    });
  } catch {
    return NextResponse.json(
      { detail: "Document metadata unavailable" },
      { status: 502 }
    );
  }
}
