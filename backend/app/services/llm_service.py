
from app.services.llm_provider import llm_provider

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
            "model": llm_provider.model,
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

        return await llm_provider.generate(payload)



llm_service = LLMService()
