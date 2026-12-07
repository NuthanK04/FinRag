import { ExternalLink, FileText } from "lucide-react";
import { getDocumentUrl } from "@/lib/document-utils";

interface PDFViewerProps {
  filename: string;
  company: string;
  financialYear: string;
  page?: number;
}

export function PDFViewer({
  filename,
  company,
  financialYear,
  page = 1,
}: PDFViewerProps) {
  const url = getDocumentUrl(filename, page);

  return (
    <section className="overflow-hidden rounded-xl border bg-card">
      <div className="flex flex-wrap items-center justify-between gap-3 border-b p-4">
        <div className="flex items-center gap-3">
          <FileText className="size-6 text-primary" />

          <div>
            <h2 className="font-semibold">
              {company} Annual Report
            </h2>
            <p className="text-xs text-muted-foreground">
              FY {financialYear} · PDF page {page}
            </p>
          </div>
        </div>

        <a
          href={url}
          target="_blank"
          rel="noopener noreferrer"
          className="inline-flex items-center gap-2 rounded-lg border px-3 py-2 text-sm hover:bg-accent"
        >
          <ExternalLink className="size-4" />
          Open full PDF
        </a>
      </div>

      <iframe
        key={url}
        src={url}
        title={`${company} Annual Report`}
        className="h-[75vh] min-h-[400px] w-full bg-muted"
      />

      <div className="border-t p-3 text-xs text-muted-foreground">
        Original annual report. PDF page numbers may differ from printed page numbers.
      </div>
    </section>
  );
}
