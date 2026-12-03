import httpx

from fastapi import APIRouter, HTTPException
from app.models.chat import ChatRequest
from app.services.rag_service import rag_service


router = APIRouter(
    prefix="/api/v1/rag",
    tags=["Financial RAG"]
)


@router.post("/ask")
async def ask_financial_question(request: ChatRequest):

    try:

        return await rag_service.generate_answer(
            request.question
        )

    except httpx.TimeoutException:

        raise HTTPException(
            status_code=504,
            detail="AI response timed out."
        )

    except httpx.HTTPError:

        raise HTTPException(
            status_code=502,
            detail="Unable to communicate with Ollama."
        )
