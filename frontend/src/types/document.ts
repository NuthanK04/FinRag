export interface AnnualReport {
  company: string;
  financial_year: string;
  filename: string;
  page_count: number;
  size_bytes: number;
  document_type: string;
}

export interface DocumentListResponse {
  total_documents: number;
  documents: AnnualReport[];
}
