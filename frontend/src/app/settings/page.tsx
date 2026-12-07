import { DashboardShell } from "@/components/layout/dashboard-shell";
import { SettingsWorkspace } from "@/components/settings/settings-workspace";

export default function SettingsPage() {
  return (
    <DashboardShell>
      <SettingsWorkspace />
    </DashboardShell>
  );
}
