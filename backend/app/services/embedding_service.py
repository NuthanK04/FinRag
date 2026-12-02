import httpx

from app.core.config import settings


class EmbeddingService:

    async def generate_embeddings(
        self,
        texts: list[str]
    ) -> list[list[float]]:

        payload = {
            "model": settings.EMBEDDING_MODEL,
            "input": texts
        }

        async with httpx.AsyncClient(timeout=300.0) as client:

            response = await client.post(
                f"{settings.OLLAMA_BASE_URL}/api/embed",
                json=payload
            )

            response.raise_for_status()

            return response.json()["embeddings"]

    async def generate_embedding(
        self,
        text: str
    ) -> list[float]:

        embeddings = await self.generate_embeddings([text])

        return embeddings[0]


embedding_service = EmbeddingService()
