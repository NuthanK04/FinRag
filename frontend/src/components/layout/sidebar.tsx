"use client";

import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import {
  Sparkles,
  LayoutDashboard,
  Building2,
  ChartNoAxesCombined,
  FileText,
  History,
  Settings,
  Code2,
  Plus,
} from "lucide-react";
import { Logo } from "@/components/branding/logo";

const navigation = [
  { label: "AI Research", href: "/", icon: Sparkles, ready: true },
  { label: "Overview", href: "/overview", icon: LayoutDashboard, ready: true },
  { label: "Companies", href: "/companies", icon: Building2, ready: true },
  { label: "Compare", href: "/compare", icon: ChartNoAxesCombined, ready: true },
  { label: "Reports", href: "/reports", icon: FileText, ready: true },
  { label: "History", href: "/history", icon: History, ready: true },
];

export function Sidebar() {
  const pathname = usePathname();
  const router = useRouter();

  return (
    <aside className="sticky top-0 hidden h-dvh w-64 shrink-0 flex-col border-r bg-sidebar lg:flex">
      <div className="px-5 py-6">
        <Link href="/">
          <Logo />
        </Link>
      </div>

      <div className="px-4 pb-5">
        <Link
          href="/"
          onClick={(event) => { event.preventDefault(); router.push(`/?session=${crypto.randomUUID()}`); }}
          className="flex items-center justify-center gap-2 rounded-lg bg-primary px-4 py-3 text-sm font-medium text-primary-foreground"
        >
          <Plus className="size-4" />
          New Research
        </Link>
      </div>

      <nav className="flex-1 space-y-1 overflow-y-auto px-4">
        <p className="mb-3 px-3 text-xs font-semibold tracking-wider text-muted-foreground">
          WORKSPACE
        </p>

        {navigation.map(({ label, href, icon: Icon, ready }) => {
          const active = pathname === href ||
            (href === "/" && pathname === "/research");

          const classes = `flex items-center gap-3 rounded-lg px-3 py-3 text-sm transition-colors ${
            active
              ? "bg-sidebar-accent font-medium text-sidebar-accent-foreground"
              : "text-sidebar-foreground hover:bg-muted"
          }`;

          return ready ? (
            <Link
              key={href}
              href={href}
              aria-current={active ? "page" : undefined}
              className={classes}
            >
              <Icon className="size-4" />
              {label}
            </Link>
          ) : (
            <div key={href} className="flex items-center gap-3 rounded-lg px-3 py-3 text-sm text-muted-foreground opacity-60">
              <Icon className="size-4" />
              {label}
              <span className="ml-auto text-[10px]">Soon</span>
            </div>
          );
        })}
      </nav>

      <div className="space-y-2 border-t p-4">
        <Link href="/developer" className="flex items-center gap-3 rounded-lg px-3 py-2 text-sm text-muted-foreground hover:bg-accent hover:text-foreground">
          <Code2 className="size-4" />
          Developer Tools
        </Link>
        <div className="flex items-center gap-3 px-3 py-2 text-sm text-muted-foreground">
          <Settings className="size-4" />
          Settings
        </div>
        <p className="px-3 pt-2 text-xs text-muted-foreground">
          FinRAG v1.0
        </p>
      </div>
    </aside>
  );
}
