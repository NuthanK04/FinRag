import { connection } from "next/server";
import { proxyBackend } from "@/lib/api/backend";

export async function GET() {
  await connection();
  return proxyBackend("/api/v1/financial/health");
}
