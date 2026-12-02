from pathlib import Path

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams


STORAGE_PATH = (
    Path(__file__).resolve().parents[3]
    / "datasets"
    / "qdrant_storage"
)

COLLECTION_NAME = "financial_documents"
VECTOR_SIZE = 1024


class VectorStore:

    def __init__(self):

        self.client = QdrantClient(
            path=str(STORAGE_PATH)
        )

        if not self.client.collection_exists(
            COLLECTION_NAME
        ):

            self.client.create_collection(
                collection_name=COLLECTION_NAME,
                vectors_config=VectorParams(
                    size=VECTOR_SIZE,
                    distance=Distance.COSINE
                )
            )

    def close(self):
        self.client.close()


