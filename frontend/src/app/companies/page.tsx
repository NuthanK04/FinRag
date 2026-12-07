import { DashboardShell } from "@/components/layout/dashboard-shell";
import { CompanyWorkspace } from "@/components/companies/company-workspace";

export default function CompaniesPage() {
  return (
    <DashboardShell>
      <CompanyWorkspace />
    </DashboardShell>
  );
}
