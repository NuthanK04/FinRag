import { proxyBackend } from "@/lib/api/backend";

export async function GET() {
  return proxyBackend("/api/v1/financial/health");
}
