import re
import unicodedata


class TextCleaner:

    def clean(self, text: str) -> str:

        text = unicodedata.normalize("NFC", text)

        text = text.replace("\u00ad", "")
        text = text.replace("\u200b", "")
        text = text.replace("\ufeff", "")

        text = re.sub(r"[ \t]+", " ", text)

        text = re.sub(r"\n{3,}", "\n\n", text)

        return text.strip()

    def is_valid_chunk(self, text: str) -> bool:

        if len(text.strip()) < 100:
            return False

        if len(text.split()) < 15:
            return False

        if not any(char.isalpha() for char in text):
            return False

        return True


text_cleaner = TextCleaner()
