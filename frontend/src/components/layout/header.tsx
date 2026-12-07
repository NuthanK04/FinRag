"use client";

import { useState } from "react";
import { usePathname } from "next/navigation";
import Link from "next/link";
import { Menu, X, Sparkles, LayoutDashboard } from "lucide-react";
import { ThemeSwitcher } from "@/components/layout/theme-switcher";
import { Logo } from "@/components/branding/logo";

const pageNames: Record<string, string> = {
  "/": "AI Research",
  "/research": "AI Research",
  "/overview": "Overview",
  "/companies": "Companies",
  "/compare": "Compare",
  "/reports": "Reports",
  "/history": "History",
};

export function Header() {
  const pathname = usePathname();
  const [menuOpen, setMenuOpen] = useState(false);

  return (
    <header className="sticky top-0 z-30 border-b bg-background/95 backdrop-blur">
      <div className="flex h-16 items-center justify-between gap-3 px-4 md:px-8">
        <div className="flex items-center gap-3 lg:hidden">
          <button
            type="button"
            aria-label="Toggle navigation"
            aria-expanded={menuOpen}
            onClick={() => setMenuOpen(!menuOpen)}
            className="rounded-lg border p-2"
          >
            {menuOpen ? <X className="size-5" /> : <Menu className="size-5" />}
          </button>
          <Link href="/" className="font-semibold">FinRAG</Link>
        </div>

        <div className="hidden items-center gap-2 text-sm lg:flex">
          <span className="text-muted-foreground">Workspace</span>
          <span className="text-muted-foreground">/</span>
          <span className="font-medium">
            {pageNames[pathname] ?? "Workspace"}
          </span>
        </div>

        <div className="flex items-center gap-3">
          <ThemeSwitcher />
          <div className="hidden size-9 items-center justify-center rounded-full bg-accent text-sm font-semibold text-accent-foreground sm:flex">
            NK
          </div>
        </div>
      </div>

      {menuOpen && (
        <nav className="space-y-2 border-t bg-card p-4 lg:hidden">
          <div className="mb-4">
            <Logo />
          </div>
          <Link href="/" onClick={() => setMenuOpen(false)} className="flex items-center gap-3 rounded-lg p-3 hover:bg-accent">
            <Sparkles className="size-4" />
            AI Research
          </Link>
          <Link href="/overview" onClick={() => setMenuOpen(false)} className="flex items-center gap-3 rounded-lg p-3 hover:bg-accent">
            <LayoutDashboard className="size-4" />
            Overview
          </Link>
        </nav>
      )}
    </header>
  );
}
