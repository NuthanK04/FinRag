import { backendFetch } from "@/lib/server/backend-fetch";
import { NextResponse } from "next/server";

export async function GET(
  request: Request,
  { params }: { params: Promise<{ filename: string }> }
) {
  try {
    const { filename } = await params;
    const base = process.env.FINRAG_API_URL ?? "http://127.0.0.1:8000";

    const headers = new Headers();

    for (const name of ["range", "if-range"]) {
      const value = request.headers.get(name);
      if (value) headers.set(name, value);
    }

    const upstream = await backendFetch(
      `${base}/api/v1/documents/${encodeURIComponent(filename)}/pdf`,
      {
        headers,
        cache: "no-store",
        signal: request.signal,
      }
    );

    const responseHeaders = new Headers();

    for (const name of [
      "content-type",
      "content-length",
      "content-disposition",
      "content-range",
      "accept-ranges",
      "etag",
      "last-modified",
    ]) {
      const value = upstream.headers.get(name);
      if (value) responseHeaders.set(name, value);
    }

    responseHeaders.set("X-Content-Type-Options", "nosniff");

    return new Response(upstream.body, {
      status: upstream.status,
      headers: responseHeaders,
    });
  } catch {
    return NextResponse.json(
      { detail: "PDF service unavailable" },
      { status: 502 }
    );
  }
}
