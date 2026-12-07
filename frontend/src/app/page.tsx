import { DashboardShell } from "@/components/layout/dashboard-shell";
import { Building2, Database, FileText, Plug } from "lucide-react";

const metrics = [
  {
    label: "Companies Covered",
    value: "5",
    description: "Indian IT sector",
    icon: Building2,
  },
  {
    label: "Verified Records",
    value: "184",
    description: "Financial database",
    icon: Database,
  },
  {
    label: "Indexed Chunks",
    value: "15,235",
    description: "Annual report evidence",
    icon: FileText,
  },
  {
    label: "MCP Tools",
    value: "12",
    description: "Intelligence capabilities",
    icon: Plug,
  },
];

export default function Home() {
  return (
    <DashboardShell>
      <div className="space-y-8">
        <div>
          <p className="mb-2 text-sm font-medium text-primary">
            FINANCIAL RESEARCH WORKSPACE
          </p>

          <h1 className="text-3xl font-semibold tracking-tight">
            Financial Intelligence
          </h1>

          <p className="mt-2 text-sm text-muted-foreground">
            Explore company performance, financial statements and
            evidence-backed research.
          </p>
        </div>

        <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
          {metrics.map(({ label, value, description, icon: Icon }) => (
            <div
              key={label}
              className="rounded-xl border bg-card p-5"
            >
              <div className="flex items-center justify-between">
                <p className="text-sm font-medium text-muted-foreground">
                  {label}
                </p>
                <Icon className="size-4 text-primary" />
              </div>

              <p className="mt-4 text-3xl font-semibold tracking-tight">
                {value}
              </p>

              <p className="mt-2 text-xs text-muted-foreground">
                {description}
              </p>
            </div>
          ))}
        </div>
      </div>
    </DashboardShell>
  );
}
