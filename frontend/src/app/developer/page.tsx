import { DashboardShell } from "@/components/layout/dashboard-shell";
import { DeveloperWorkspace } from "@/components/developer/developer-workspace";

export default function DeveloperPage() {
  return (
    <DashboardShell>
      <DeveloperWorkspace />
    </DashboardShell>
  );
}
