import { Activity, CheckCircle2, AlertCircle, Loader2 } from "lucide-react";

interface ServiceStatusProps {
  name: string;
  description: string;
  status?: string;
  loading: boolean;
  error: boolean;
}

export function ServiceStatus({
  name,
  description,
  status,
  loading,
  error,
}: ServiceStatusProps) {
  const healthy =
    !error && (status === "healthy" || status === "ready");

  return (
    <article className="rounded-xl border bg-card p-5">
      <div className="flex items-center justify-between gap-3">
        <div className="rounded-lg bg-primary/10 p-3">
          <Activity className="size-5 text-primary" />
        </div>

        <div className={`flex items-center gap-2 text-xs ${
          healthy
            ? "text-emerald-600 dark:text-emerald-400"
            : error
              ? "text-destructive"
              : "text-muted-foreground"
        }`}>
          {loading ? (
            <Loader2 className="size-4 animate-spin" />
          ) : healthy ? (
            <CheckCircle2 className="size-4" />
          ) : (
            <AlertCircle className="size-4" />
          )}

          {loading
            ? "Checking"
            : error
              ? "Unavailable"
              : status ?? "Unknown"}
        </div>
      </div>

      <h3 className="mt-4 font-semibold">{name}</h3>

      <p className="mt-1 text-xs text-muted-foreground">
        {description}
      </p>
    </article>
  );
}
