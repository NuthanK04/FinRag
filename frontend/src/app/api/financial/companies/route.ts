import { financialProxy } from "@/lib/server/financial-proxy";

export async function GET(request: Request) {
  return financialProxy(request, "companies");
}
