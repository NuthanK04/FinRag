
import httpx

from app.core.config import settings


class LLMProvider:

    @property
    def model(self):
        if settings.LLM_PROVIDER == "gemini":
            return settings.GEMINI_MODEL

        return settings.LLM_MODEL

    async def generate(self, payload):

        if settings.LLM_PROVIDER == "gemini":
            return await self.generate_gemini(payload)

        if settings.LLM_PROVIDER == "ollama":
            return await self.generate_ollama(payload)

        raise RuntimeError("Unsupported LLM provider")

    async def generate_ollama(self, payload):

        async with httpx.AsyncClient(timeout=300) as client:

            response = await client.post(
                f"{settings.OLLAMA_BASE_URL}/api/chat",
                json=payload
            )

            response.raise_for_status()

            return response.json()["message"]["content"]

    async def generate_gemini(self, payload):

        if not settings.GEMINI_API_KEY:
            raise RuntimeError("Gemini API key is missing")

        system_messages = []
        contents = []

        for message in payload["messages"]:

            role = message["role"]
            content = message["content"]

            if role == "system":
                system_messages.append(content)
                continue

            contents.append({
                "role": "model" if role == "assistant" else "user",
                "parts": [{"text": content}]
            })

        options = payload.get("options", {})

        body = {
            "contents": contents,
            "generationConfig": {
                "temperature": options.get("temperature", 0.1),
                "maxOutputTokens": 4096
            }
        }

        if system_messages:
            body["systemInstruction"] = {
                "parts": [
                    {"text": "\n\n".join(system_messages)}
                ]
            }

        if isinstance(payload.get("format"), dict):

            body["generationConfig"]["responseMimeType"] = (
                "application/json"
            )

            body["generationConfig"]["responseJsonSchema"] = (
                payload["format"]
            )

        url = (
            "https://generativelanguage.googleapis.com/v1beta/"
            f"models/{settings.GEMINI_MODEL}:generateContent"
        )

        async with httpx.AsyncClient(timeout=120) as client:

            response = await client.post(
                url,
                headers={
                    "x-goog-api-key": settings.GEMINI_API_KEY
                },
                json=body
            )

            response.raise_for_status()
            data = response.json()

        candidates = data.get("candidates", [])

        if not candidates:
            raise RuntimeError("Gemini returned no candidates")

        candidate = candidates[0]

        if candidate.get("finishReason") != "STOP":
            raise RuntimeError("Gemini response incomplete or blocked")

        parts = candidate.get("content", {}).get("parts", [])

        result = "".join(
            part.get("text", "")
            for part in parts
            if not part.get("thought")
        ).strip()

        if not result:
            raise RuntimeError("Gemini returned an empty response")

        return result


llm_provider = LLMProvider()
