import { DashboardShell } from "@/components/layout/dashboard-shell";
import { ComparisonWorkspace } from "@/components/compare/comparison-workspace";

export default function ComparePage() {
  return (
    <DashboardShell>
      <ComparisonWorkspace />
    </DashboardShell>
  );
}
