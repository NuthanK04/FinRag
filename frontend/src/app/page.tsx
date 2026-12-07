import { Suspense } from "react";
import { DashboardShell } from "@/components/layout/dashboard-shell";
import { ResearchWorkspace } from "@/components/research/research-workspace";

type ResearchPageProps = {
  searchParams: Promise<{ session?: string }>;
};

async function ResearchSession({
  searchParams,
}: ResearchPageProps) {
  const { session } = await searchParams;

  return <ResearchWorkspace key={session ?? "default"} />;
}

export default function ResearchPage({
  searchParams,
}: ResearchPageProps) {
  return (
    <DashboardShell>
      <Suspense fallback={<div className="py-12 text-center text-sm text-muted-foreground">Loading research workspace...</div>}>
        <ResearchSession searchParams={searchParams} />
      </Suspense>
    </DashboardShell>
  );
}
