import httpx
from app.core.config import settings

from app.mcp.config import mcp_config


class FinRAGAPIClient:

    async def request(
        self,
        method: str,
        endpoint: str,
        params: dict | None = None,
        payload: dict | None = None
    ):
        url = f"{mcp_config.API_BASE_URL}{endpoint}"

        try:
            async with httpx.AsyncClient(
                timeout=mcp_config.REQUEST_TIMEOUT,
                headers={
                    "X-FinRAG-API-Key": settings.FINRAG_API_KEY
                }
            ) as client:

                response = await client.request(
                    method=method,
                    url=url,
                    params=params,
                    json=payload
                )

                response.raise_for_status()
                return response.json()

        except httpx.TimeoutException:
            raise RuntimeError(
                "FinRAG backend request timed out."
            ) from None

        except httpx.ConnectError:
            raise RuntimeError(
                "FinRAG backend is unavailable. Start FastAPI."
            ) from None

        except httpx.HTTPStatusError as exc:
            raise RuntimeError(
                f"FinRAG API returned HTTP {exc.response.status_code}."
            ) from None

    async def get(self, endpoint, params=None):
        return await self.request(
            "GET", endpoint, params=params
        )

    async def post(self, endpoint, payload=None):
        return await self.request(
            "POST", endpoint, payload=payload
        )


api_client = FinRAGAPIClient()
