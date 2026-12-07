"use client";

import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import { Plus } from "lucide-react";
import { navigation, isActiveRoute } from "@/lib/navigation";

export function Sidebar() {
  const pathname = usePathname();
  const router = useRouter();

  return (
    <aside className="sticky top-0 hidden h-dvh w-64 shrink-0 flex-col border-r bg-sidebar lg:flex">
      <Link href="/" className="flex items-center gap-3 px-6 py-6">
        <div className="flex size-10 items-center justify-center rounded-xl bg-primary text-xl font-bold text-primary-foreground">
          F
        </div>
        <div>
          <p className="text-lg font-bold tracking-tight">FinRAG</p>
          <p className="text-[10px] text-muted-foreground">Financial Intelligence</p>
        </div>
      </Link>

      <div className="px-4 pb-5">
        <button
          onClick={() => router.push(`/?session=${crypto.randomUUID()}`)}
          className="flex w-full items-center justify-center gap-2 rounded-xl bg-primary px-4 py-3 text-sm font-medium text-primary-foreground transition-opacity hover:opacity-90"
        >
          <Plus className="size-4" />
          New Research
        </button>
      </div>

      <nav aria-label="Main navigation" className="flex-1 space-y-1 overflow-y-auto px-3">
        <p className="px-3 pb-2 text-[10px] font-semibold uppercase tracking-widest text-muted-foreground">
          Workspace
        </p>

        {navigation.slice(0, 6).map((item) => {
          const active = isActiveRoute(pathname, item.href);

          return (
            <Link
              key={item.href}
              href={item.href}
              aria-current={active ? "page" : undefined}
              className={`flex items-center gap-3 rounded-lg px-3 py-3 text-sm transition-colors ${
                active
                  ? "bg-sidebar-accent font-medium text-sidebar-accent-foreground"
                  : "text-sidebar-foreground hover:bg-sidebar-accent"
              }`}
            >
              <item.icon className="size-4 shrink-0" />
              {item.label}
            </Link>
          );
        })}
      </nav>

      <div className="space-y-1 border-t p-3">
        {navigation.slice(6).map((item) => (
          <Link
            key={item.href}
            href={item.href}
            aria-current={isActiveRoute(pathname, item.href) ? "page" : undefined}
            className={`flex items-center gap-3 rounded-lg px-3 py-3 text-sm ${
              isActiveRoute(pathname, item.href)
                ? "bg-sidebar-accent text-sidebar-accent-foreground"
                : "text-muted-foreground hover:bg-sidebar-accent"
            }`}
          >
            <item.icon className="size-4" />
            {item.label}
          </Link>
        ))}

        <div className="mt-3 border-t px-3 pt-4">
          <p className="text-xs font-medium">FinRAG v1.0.0</p>
          <p className="mt-1 text-[10px] text-muted-foreground">
            Agentic Financial Intelligence
          </p>
        </div>
      </div>
    </aside>
  );
}
