from pathlib import Path
import pymupdf


class EvidenceExtractor:

    def extract(self, file_path, page_number):

        path = Path(file_path)

        with pymupdf.open(path) as pdf:

            if not 1 <= page_number <= len(pdf):
                raise ValueError("Invalid page number")

            page = pdf[page_number - 1]

            words = []

            for word in page.get_text("words"):

                words.append({
                    "text": word[4],
                    "x0": round(word[0], 2),
                    "y0": round(word[1], 2),
                    "x1": round(word[2], 2),
                    "y1": round(word[3], 2),
                    "block": word[5],
                    "line": word[6]
                })

            return {
                "source": path.name,
                "page": page_number,
                "width": page.rect.width,
                "height": page.rect.height,
                "text": page.get_text(sort=True),
                "words": words
            }

    def render_page(
        self,
        file_path,
        page_number,
        output_path
    ):

        output = Path(output_path)
        output.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with pymupdf.open(file_path) as pdf:

            if not 1 <= page_number <= len(pdf):
                raise ValueError("Invalid page number")

            page = pdf[page_number - 1]

            pixmap = page.get_pixmap(dpi=180)

            pixmap.save(str(output))

        return output


evidence_extractor = EvidenceExtractor()
