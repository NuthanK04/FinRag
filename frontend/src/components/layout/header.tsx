import { ThemeSwitcher } from "@/components/layout/theme-switcher";
import { Logo } from "@/components/branding/logo";

export function Header() {
  return (
    <header className="sticky top-0 z-30 flex h-16 items-center justify-between border-b bg-background/95 px-4 backdrop-blur md:px-8">
      <div className="lg:hidden">
        <Logo />
      </div>

      <div className="hidden items-center gap-2 text-sm lg:flex">
        <span className="text-muted-foreground">Workspace</span>
        <span className="text-muted-foreground">/</span>
        <span className="font-medium">Overview</span>
      </div>

      <div className="flex items-center gap-4">
        <ThemeSwitcher />

        <div className="flex size-9 items-center justify-center rounded-full bg-accent text-sm font-semibold text-accent-foreground">
          NK
        </div>
      </div>
    </header>
  );
}
