import {
  Sparkles,
  LayoutDashboard,
  Building2,
  ChartNoAxesCombined,
  FileText,
  History,
  Code2,
  Settings,
} from "lucide-react";

export const navigation = [
  { label: "AI Research", href: "/", icon: Sparkles },
  { label: "Overview", href: "/overview", icon: LayoutDashboard },
  { label: "Companies", href: "/companies", icon: Building2 },
  { label: "Compare", href: "/compare", icon: ChartNoAxesCombined },
  { label: "Reports", href: "/reports", icon: FileText },
  { label: "History", href: "/history", icon: History },
  { label: "Developer Tools", href: "/developer", icon: Code2 },
  { label: "Settings", href: "/settings", icon: Settings },
];

export function isActiveRoute(pathname: string, href: string) {
  if (href === "/") {
    return pathname === "/" || pathname === "/research";
  }

  return pathname === href || pathname.startsWith(`${href}/`);
}
