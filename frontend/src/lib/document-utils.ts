export function getDocumentUrl(
  filename: string,
  page: number = 1
): string {
  const safePage = Number.isInteger(page) && page > 0 ? page : 1;

  return `/api/documents/${encodeURIComponent(filename)}/pdf#page=${safePage}`;
}
