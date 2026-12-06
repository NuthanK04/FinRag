import os


class MCPConfig:
    SERVER_NAME = "FinRAG"
    API_BASE_URL = os.getenv(
        "FINRAG_API_URL",
        "http://127.0.0.1:8000"
    ).rstrip("/")
    REQUEST_TIMEOUT = 950.0


mcp_config = MCPConfig()
