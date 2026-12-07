
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "FinRAG"
    FINRAG_API_KEY: str = ""
    FINRAG_REQUIRE_API_KEY: bool = False

    APP_VERSION: str = "1.0.0"

    OLLAMA_BASE_URL: str = "http://localhost:11434"
    LLM_MODEL: str = "qwen2.5:7b"
    EMBEDDING_MODEL: str = "bge-m3"

    QDRANT_URL: str = ""
    QDRANT_API_KEY: str = ""

    LLM_PROVIDER: str = "ollama"
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-3.6-flash"

    EMBEDDING_PROVIDER: str = "ollama"
    CF_ACCOUNT_ID: str = ""
    CF_API_TOKEN: str = ""
    CF_EMBEDDING_MODEL: str = "@cf/baai/bge-m3"

    SUPABASE_URL: str = ""
    SUPABASE_SECRET_KEY: str = ""
    SUPABASE_BUCKET: str = "annual-reports"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
