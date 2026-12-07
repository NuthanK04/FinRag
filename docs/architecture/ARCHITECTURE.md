# System Architecture

```mermaid
flowchart TD
    U[User] --> A[Next.js Frontend]
    A --> B[Authenticated API Proxy]
    B --> C[FastAPI Backend]
    M[MCP Client] --> C
    C --> D[LangGraph Supervisor]
    D --> E[Financial Agent]
    D --> F[Research Agent]
    D --> G[Risk Agent]
    E --> H[(PostgreSQL)]
    F --> I[Hybrid Retrieval]
    G --> I
    I --> J[(Qdrant)]
    I --> K[BM25 Search]
    I --> L[Ollama Embeddings]
    E --> N[Evidence Validation]
    F --> N
    G --> N
    N --> O[Response Agent]
    O --> P[Response Guard]
    P --> Q[Answer with Citations]
```
