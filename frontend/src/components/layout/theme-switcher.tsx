"use client";

import { useTheme } from "next-themes";
import { Sun, Moon, Monitor } from "lucide-react";

export function ThemeSwitcher() {
  const { setTheme } = useTheme();

  const themes = [
    { name: "light", label: "Light", icon: Sun },
    { name: "dark", label: "Dark", icon: Moon },
    { name: "system", label: "System", icon: Monitor },
  ];

  return (
    <div className="inline-flex items-center gap-1 rounded-lg border bg-card p-1">
      {themes.map(({ name, label, icon: Icon }) => (
        <button
          key={name}
          type="button"
          title={label}
          aria-label={`${label} theme`}
          onClick={() => setTheme(name)}
          className="flex h-8 w-8 items-center justify-center rounded-md text-muted-foreground transition-colors hover:bg-accent hover:text-accent-foreground focus-visible:outline-2 focus-visible:outline-ring"
        >
          <Icon className="h-4 w-4" />
        </button>
      ))}
    </div>
  );
}
