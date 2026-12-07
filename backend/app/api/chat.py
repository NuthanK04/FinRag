
import httpx

from fastapi import APIRouter, HTTPException

from app.models.chat import ChatRequest, ChatResponse
from app.services.llm_service import llm_service
from app.services.llm_provider import llm_provider


router = APIRouter(
    prefix="/api/v1",
    tags=["AI Chat"]
)


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    try:
        answer = await llm_service.generate_response(
            request.question
        )

        return ChatResponse(
            question=request.question,
            answer=answer,
            model=llm_provider.model
        )

    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="The LLM took too long to respond."
        )

    except httpx.ConnectError:
        raise HTTPException(
            status_code=503,
            detail="The configured LLM provider is unavailable."
        )

    except httpx.HTTPError:
        raise HTTPException(
            status_code=502,
            detail="Unable to communicate with the LLM provider."
        )
