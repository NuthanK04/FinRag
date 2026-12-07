import {
  LayoutDashboard,
  Sparkles,
  Building2,
  ChartNoAxesCombined,
  Calculator,
  ShieldCheck,
  FileText,
  Network,
  Plug,
  Settings,
} from "lucide-react";
import { Logo } from "@/components/branding/logo";

const navigation = [
  { label: "Overview", icon: LayoutDashboard },
  { label: "AI Research", icon: Sparkles },
  { label: "Companies", icon: Building2 },
  { label: "Compare Companies", icon: ChartNoAxesCombined },
  { label: "Financial Ratios", icon: Calculator },
  { label: "Risk Analysis", icon: ShieldCheck },
];

const resources = [
  { label: "Annual Reports", icon: FileText },
  { label: "Agent Monitor", icon: Network },
  { label: "MCP Tools", icon: Plug },
  { label: "Settings", icon: Settings },
];

export function Sidebar() {
  return (
    <aside className="hidden min-h-screen w-64 shrink-0 flex-col border-r bg-sidebar lg:flex">
      <div className="border-b px-6 py-6">
        <Logo />
      </div>

      <nav className="flex-1 space-y-8 px-4 py-6">
        <div>
          <p className="mb-3 px-3 text-xs font-semibold tracking-wider text-muted-foreground">
            WORKSPACE
          </p>

          <div className="space-y-1">
            {navigation.map(({ label, icon: Icon }, index) => (
              <div
                key={label}
                className={`flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm font-medium ${
                  index === 0
                    ? "bg-sidebar-accent text-sidebar-accent-foreground"
                    : "text-muted-foreground"
                }`}
              >
                <Icon className="size-4" />
                {label}
              </div>
            ))}
          </div>
        </div>

        <div>
          <p className="mb-3 px-3 text-xs font-semibold tracking-wider text-muted-foreground">
            INTELLIGENCE
          </p>

          <div className="space-y-1">
            {resources.map(({ label, icon: Icon }) => (
              <div
                key={label}
                className="flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm font-medium text-muted-foreground"
              >
                <Icon className="size-4" />
                {label}
              </div>
            ))}
          </div>
        </div>
      </nav>

      <div className="border-t px-6 py-5">
        <p className="text-sm font-medium">FinRAG v1.0</p>
        <p className="mt-1 text-xs text-muted-foreground">
          Financial Research Platform
        </p>
      </div>
    </aside>
  );
}
