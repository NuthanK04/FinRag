from langchain_text_splitters import RecursiveCharacterTextSplitter


class TextChunker:

    def __init__(self):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            separators=["\n\n", "\n", ". ", " ", ""]
        )

    def create_chunks(self, pages: list[dict]) -> list[dict]:

        chunks = []

        for page in pages:

            texts = self.splitter.split_text(page["text"])

            for index, text in enumerate(texts):

                chunks.append({
                    "chunk_id": f"{page['source']}_{page['page']}_{index}",
                    "source": page["source"],
                    "page": page["page"],
                    "text": text
                })

        return chunks


text_chunker = TextChunker()
