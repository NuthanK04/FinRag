import { DashboardShell } from "@/components/layout/dashboard-shell";
import { ResearchWorkspace } from "@/components/research/research-workspace";

export default function ResearchPage() {
  return (
    <DashboardShell>
      <ResearchWorkspace />
    </DashboardShell>
  );
}
