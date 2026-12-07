from app.api.documents import router as documents_router
from app.api.agent import router as agent_router
from fastapi import FastAPI

from app.api.chat import router as chat_router
from app.api.rag import router as rag_router
from app.api.financial import router as financial_router
from app.core.config import settings


app = FastAPI(
    title="FinRAG API",
    description="Agentic AI-Powered Financial Intelligence Platform",
    version=settings.APP_VERSION
)

app.include_router(chat_router)
app.include_router(rag_router)
app.include_router(financial_router)


@app.get("/")
def root():

    return {
        "message": "Welcome to FinRAG API",
        "version": settings.APP_VERSION,
        "status": "running"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "FinRAG Backend"
    }

app.include_router(agent_router)

app.include_router(documents_router)


from app.middleware.security import SecurityMiddleware
app.add_middleware(SecurityMiddleware)
