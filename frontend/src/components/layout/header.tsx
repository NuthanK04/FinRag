"use client";

import { useState } from "react";
import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import { Menu, X, Plus } from "lucide-react";
import { useTheme } from "next-themes";
import { navigation, isActiveRoute } from "@/lib/navigation";

export function Header() {
  const pathname = usePathname();
  const router = useRouter();
  const [menuOpen, setMenuOpen] = useState(false);
  const { setTheme } = useTheme();

  const activePage = navigation.find(
    (item) => isActiveRoute(pathname, item.href)
  );

  function newResearch() {
    setMenuOpen(false);
    router.push(`/?session=${crypto.randomUUID()}`);
  }

  return (
    <header className="sticky top-0 z-40 border-b bg-background/95 backdrop-blur">
      <div className="flex h-16 items-center justify-between gap-3 px-4 md:px-6">
        <div className="flex min-w-0 items-center gap-3">
          <button
            onClick={() => setMenuOpen(!menuOpen)}
            aria-label={menuOpen ? "Close navigation" : "Open navigation"}
            aria-expanded={menuOpen}
            aria-controls="mobile-navigation"
            className="rounded-lg border p-2 hover:bg-accent lg:hidden"
          >
            {menuOpen ? <X className="size-5" /> : <Menu className="size-5" />}
          </button>

          <span className="truncate text-sm font-semibold">
            {activePage?.label ?? "FinRAG"}
          </span>
        </div>

        <div className="flex shrink-0 items-center gap-3">
          <select
            aria-label="Appearance theme"
            defaultValue=""
            onChange={(event) => {
              setTheme(event.target.value);
              event.target.value = "";
            }}
            className="rounded-lg border bg-background px-2 py-2 text-xs"
          >
            <option value="" disabled>Theme</option>
            <option value="light">Light</option>
            <option value="dark">Dark</option>
            <option value="system">System</option>
          </select>

          <Link
            href="/settings"
            aria-label="Application settings"
            className="flex size-9 items-center justify-center rounded-full bg-primary/10 text-xs font-semibold text-primary"
          >
            NK
          </Link>
        </div>
      </div>

      {menuOpen && (
        <nav
          id="mobile-navigation"
          aria-label="Mobile navigation"
          className="max-h-[75dvh] space-y-2 overflow-y-auto border-t bg-background p-4 lg:hidden"
        >
          <button
            onClick={newResearch}
            className="mb-3 flex w-full items-center justify-center gap-2 rounded-lg bg-primary p-3 text-sm text-primary-foreground"
          >
            <Plus className="size-4" />
            New Research
          </button>

          {navigation.map((item) => {
            const active = isActiveRoute(pathname, item.href);

            return (
              <Link
                key={item.href}
                href={item.href}
                onClick={() => setMenuOpen(false)}
                aria-current={active ? "page" : undefined}
                className={`flex items-center gap-3 rounded-lg p-3 text-sm ${
                  active
                    ? "bg-accent font-medium text-accent-foreground"
                    : "text-muted-foreground hover:bg-accent"
                }`}
              >
                <item.icon className="size-5" />
                {item.label}
              </Link>
            );
          })}
        </nav>
      )}
    </header>
  );
}
