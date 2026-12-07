import "server-only";

export async function backendFetch(
  url: string | URL,
  options: RequestInit = {}
): Promise<Response> {
  const headers = new Headers(options.headers);

  const apiKey = process.env.FINRAG_API_KEY;

  if (!apiKey) {
    throw new Error("FinRAG API authentication is not configured.");
  }

  headers.set("X-FinRAG-API-Key", apiKey);

  return fetch(url, {
    ...options,
    headers,
    cache: "no-store",
    redirect: "error",
  });
}
