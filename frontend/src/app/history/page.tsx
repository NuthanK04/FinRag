import { DashboardShell } from "@/components/layout/dashboard-shell";
import { HistoryWorkspace } from "@/components/history/history-workspace";

export default function HistoryPage() {
  return (
    <DashboardShell>
      <HistoryWorkspace />
    </DashboardShell>
  );
}
