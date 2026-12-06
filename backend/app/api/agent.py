import asyncio
import logging

from fastapi import APIRouter, HTTPException

from app.core.config import settings
from app.models.agent import (
    AgentRequest,
    AgentResponse,
    AgentHealthResponse,
    AgentCapabilitiesResponse
)
from app.services.agent_service import agent_service


logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/v1/agent",
    tags=["Agent Intelligence"]
)


@router.post("/ask", response_model=AgentResponse)
async def ask_agent(request: AgentRequest):

    if len(request.question.strip()) < 3:
        raise HTTPException(
            status_code=422,
            detail="Question must contain at least 3 characters."
        )

    try:
        return await agent_service.ask(request.question)

    except asyncio.TimeoutError:
        raise HTTPException(
            status_code=504,
            detail="Agent workflow timed out."
        )

    except Exception:
        logger.exception("Agent workflow failed")

        raise HTTPException(
            status_code=500,
            detail="Unable to complete the agent workflow."
        )


@router.get("/health", response_model=AgentHealthResponse)
async def agent_health():

    return AgentHealthResponse(
        status="ready",
        service="FinRAG Agent Intelligence",
        workflow="LangGraph"
    )


@router.get(
    "/capabilities",
    response_model=AgentCapabilitiesResponse
)
async def agent_capabilities():

    return AgentCapabilitiesResponse(
        agents=[
            "financial",
            "research",
            "risk"
        ],
        capabilities=[
            "Financial metric lookup",
            "Financial ratio calculation",
            "Company comparison",
            "Financial growth analysis",
            "Annual report research",
            "Business risk analysis",
            "Evidence-based responses",
            "Source citation tracking"
        ],
        companies=[
            "TCS",
            "Infosys",
            "Wipro",
            "HCLTech",
            "Tech Mahindra"
        ],
        models={
            "llm": settings.LLM_MODEL,
            "embedding": settings.EMBEDDING_MODEL
        }
    )
