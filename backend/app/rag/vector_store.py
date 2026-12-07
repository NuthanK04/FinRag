
from pathlib import Path

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

from app.core.config import settings


STORAGE_PATH = (
    Path(__file__).resolve().parents[3]
    / "datasets"
    / "qdrant_storage"
)

COLLECTION_NAME = "financial_documents"
VECTOR_SIZE = 1024


class VectorStore:

    def __init__(self):

        if settings.QDRANT_URL:

            if not settings.QDRANT_API_KEY:
                raise RuntimeError("QDRANT_API_KEY is required")

            self.client = QdrantClient(
                url=settings.QDRANT_URL,
                api_key=settings.QDRANT_API_KEY,
                timeout=60
            )

            if not self.client.collection_exists(COLLECTION_NAME):
                self.client.close()
                raise RuntimeError("Cloud collection does not exist")

        else:

            self.client = QdrantClient(
                path=str(STORAGE_PATH)
            )

            if not self.client.collection_exists(COLLECTION_NAME):

                self.client.create_collection(
                    collection_name=COLLECTION_NAME,
                    vectors_config=VectorParams(
                        size=VECTOR_SIZE,
                        distance=Distance.COSINE
                    )
                )

    def close(self):
        self.client.close()
