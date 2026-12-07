import { DashboardShell } from "@/components/layout/dashboard-shell";
import { FinancialDashboard } from "@/components/dashboard/financial-dashboard";

export default function Home() {
  return (
    <DashboardShell>
      <FinancialDashboard />
    </DashboardShell>
  );
}
