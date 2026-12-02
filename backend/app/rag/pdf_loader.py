from pathlib import Path
import pymupdf


class PDFLoader:

    def load_pdf(self, file_path: str) -> list[dict]:

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"PDF not found: {file_path}"
            )

        pages = []

        with pymupdf.open(path) as document:

            for page_number, page in enumerate(document):

                text = page.get_text(sort=True).strip()

                if text:
                    pages.append({
                        "source": path.name,
                        "page": page_number + 1,
                        "text": text
                    })

        return pages


pdf_loader = PDFLoader()
