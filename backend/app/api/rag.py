import httpx

from fastapi import APIRouter, HTTPException

from app.models.chat import ChatRequest
from app.services.rag_service import rag_service
from app.rag.query_understanding import query_understanding


router = APIRouter(
    prefix="/api/v1/rag",
    tags=["Financial RAG"]
)


@router.post("/ask")
async def ask_question(request: ChatRequest):

    try:

        return await rag_service.ask(
            request.question
        )

    except httpx.TimeoutException:

        raise HTTPException(
            status_code=504,
            detail="Financial AI response timed out"
        )

    except httpx.HTTPError:

        raise HTTPException(
            status_code=502,
            detail="Unable to communicate with Ollama"
        )


@router.post("/analyze")
async def analyze_question(request: ChatRequest):

    return query_understanding.analyze(
        request.question
    )
