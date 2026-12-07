import type { FinancialHealth } from "@/types/developer";
import type { DocumentListResponse } from "@/types/document";

export function SystemStatistics({
  financial,
  documents,
}: {
  financial?: FinancialHealth;
  documents?: DocumentListResponse;
}) {
  const statistics = [
    { label: "Companies", value: financial?.companies },
    { label: "Financial Records", value: financial?.total_records },
    { label: "Verified Records", value: financial?.verified_records },
    { label: "Unverified Records", value: financial?.unverified_records },
    { label: "Unique Financial Metrics", value: financial?.unique_metrics },
    { label: "Annual Reports", value: documents?.total_documents },
    {
      label: "Annual Report Pages",
      value: documents?.documents.reduce(
        (total, item) => total + item.page_count, 0
      ),
    },
  ];

  const verification = financial && financial.total_records > 0
    ? financial.verified_records / financial.total_records * 100
    : null;

  return (
    <section className="space-y-4">
      <h2 className="text-lg font-semibold">Knowledge Base Statistics</h2>

      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        {statistics.map((item) => (
          <article key={item.label} className="rounded-xl border bg-card p-5">
            <p className="text-xs text-muted-foreground">{item.label}</p>

            <p className="mt-3 text-2xl font-semibold">
              {item.value?.toLocaleString("en-IN") ?? "Unavailable"}
            </p>
          </article>
        ))}

        <article className="rounded-xl border bg-card p-5">
          <p className="text-xs text-muted-foreground">Verification Rate</p>

          <p className="mt-3 text-2xl font-semibold">
            {verification === null ? "Unavailable" : `${verification.toFixed(2)}%`}
          </p>

          {verification !== null && (
            <div className="mt-3 h-2 overflow-hidden rounded-full bg-muted">
              <div
                className="h-full rounded-full bg-emerald-500"
                style={{ width: `${verification}%` }}
              />
            </div>
          )}
        </article>
      </div>
    </section>
  );
}
