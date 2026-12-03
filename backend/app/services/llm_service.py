
import httpx

from app.core.config import settings


SYSTEM_PROMPT = """
You are FinRAG, an AI-powered financial research assistant.

Your responsibilities:
- Explain financial concepts clearly.
- Analyze financial information logically.
- Explain financial ratios and company performance.
- Never invent financial figures or source citations.
- Clearly state when information is unavailable.
- Do not claim access to live market data.
- Do not provide personalized investment advice.

Provide structured, accurate and concise responses.
"""


class LLMService:

    async def generate_response(self, question: str) -> str:

        payload = {
            "model": settings.LLM_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            "stream": False,
            "options": {
                "temperature": 0.2,
                "num_ctx": 4096
            }
        }

        async with httpx.AsyncClient(
            timeout=180.0
        ) as client:

            response = await client.post(
                f"{settings.OLLAMA_BASE_URL}/api/chat",
                json=payload
            )

            response.raise_for_status()

            data = response.json()

            return data["message"]["content"]


llm_service = LLMService()
