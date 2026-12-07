
import httpx
import math

from app.core.config import settings
from app.core.cache import embedding_cache


class EmbeddingService:

    @property
    def model(self):
        if settings.EMBEDDING_PROVIDER == "cloudflare":
            return settings.CF_EMBEDDING_MODEL
        return settings.EMBEDDING_MODEL

    async def generate_embeddings(
        self,
        texts: list[str]
    ) -> list[list[float]]:

        if not texts:
            return []

        if settings.EMBEDDING_PROVIDER == "cloudflare":

            if not settings.CF_ACCOUNT_ID or not settings.CF_API_TOKEN:
                raise RuntimeError("Cloudflare credentials missing")

            url = (
                "https://api.cloudflare.com/client/v4/accounts/"
                f"{settings.CF_ACCOUNT_ID}/ai/run/"
                f"{settings.CF_EMBEDDING_MODEL}"
            )

            async with httpx.AsyncClient(timeout=120) as client:

                response = await client.post(
                    url,
                    headers={
                        "Authorization": f"Bearer {settings.CF_API_TOKEN}"
                    },
                    json={"text": texts}
                )

                response.raise_for_status()
                data = response.json()

                if not data.get("success"):
                    raise RuntimeError("Cloudflare embedding request failed")

                vectors = data["result"]["data"]

        elif settings.EMBEDDING_PROVIDER == "ollama":

            async with httpx.AsyncClient(timeout=300) as client:

                response = await client.post(
                    f"{settings.OLLAMA_BASE_URL}/api/embed",
                    json={
                        "model": settings.EMBEDDING_MODEL,
                        "input": texts
                    }
                )

                response.raise_for_status()
                vectors = response.json()["embeddings"]

        else:
            raise RuntimeError("Unsupported embedding provider")

        if len(vectors) != len(texts):
            raise RuntimeError("Embedding count mismatch")

        for vector in vectors:
            if len(vector) != 1024:
                raise RuntimeError("Invalid embedding dimensions")
            if not all(math.isfinite(value) for value in vector):
                raise RuntimeError("Invalid embedding values")

        return vectors

    async def generate_embedding(
        self,
        text: str
    ) -> list[float]:

        cache_key = (
            settings.EMBEDDING_PROVIDER,
            settings.CF_ACCOUNT_ID
            if settings.EMBEDDING_PROVIDER == "cloudflare"
            else settings.OLLAMA_BASE_URL,
            self.model,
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
