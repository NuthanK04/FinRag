import httpx

from app.core.config import settings
from app.core.cache import embedding_cache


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

        cache_key = (
            settings.OLLAMA_BASE_URL,
            settings.EMBEDDING_MODEL,
            text
        )

        cached = embedding_cache.get(cache_key)

        if cached is not None:
            return list(cached)

        embeddings = await self.generate_embeddings([text])

        vector = embeddings[0]

        embedding_cache.set(cache_key, tuple(vector))

        return vector


embedding_service = EmbeddingService()
