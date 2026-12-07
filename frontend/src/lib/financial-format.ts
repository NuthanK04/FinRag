export function metricLabel(name: string): string {
  return name.replaceAll("_", " ").replace(
    /\b\w/g,
    (character) => character.toUpperCase()
  );
}

export function formatFinancial(
  value: string | number | null,
  unit: string
): string {
  if (value === null || value === "") return "Unavailable";

  const number = Number(value);

  if (!Number.isFinite(number)) return "Unavailable";

  const formatted = number.toLocaleString("en-IN", {
    maximumFractionDigits: 2,
  });

  if (unit === "crore") return `₹${formatted} Cr`;
  if (unit === "per_share") return `₹${formatted}`;
  if (unit === "percent") return `${formatted}%`;
  if (unit === "ratio" || unit === "times") return `${formatted}x`;

  return `${formatted} ${unit}`;
}
