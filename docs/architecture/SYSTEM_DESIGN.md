# FinRAG System Design

## Architecture Overview

FinRAG follows a modular architecture separating presentation, API services, agent orchestration, retrieval and persistent storage.

## Presentation Layer

- Next.js and TypeScript
- Tailwind CSS and Shadcn UI
- TanStack Query
- Recharts
- Server-side authenticated API proxy

## Backend Layer

- FastAPI REST APIs
- Pydantic request and response validation
- SQLAlchemy database access
- API authentication middleware
- Request rate limiting
- In-memory TTL caching

## Agent Orchestration

LangGraph coordinates the following agents:

1. Supervisor Agent - understands queries and selects agents.
2. Financial Agent - retrieves structured financial records and performs calculations.
3. Research Agent - retrieves relevant annual report evidence.
4. Risk Agent - identifies documented company risks.
5. Validation Agent - validates financial results and source references.
6. Response Agent - generates structured answers.
7. Response Guard - checks response structure and citations.

## Retrieval Pipeline

1. PDF text extraction.
2. Text cleaning and chunking.
3. BGE-M3 embedding generation.
4. Qdrant vector indexing.
5. Dense semantic retrieval.
6. BM25 keyword retrieval.
7. Reciprocal Rank Fusion.
8. Relevance reranking.
9. Evidence selection.
10. Response generation.

## Storage Architecture

PostgreSQL stores structured financial metrics and their source metadata.

Qdrant stores document embeddings and searchable text chunks.

Annual report PDFs are mounted into the backend container as read-only files.

Browser local storage maintains research history.

## Performance Optimization

- Embedding cache
- Retrieval cache
- BM25 index cache
- Database connection pooling
- Asynchronous HTTP requests
- Frontend query caching

## Security Architecture

- Server-side API key handling
- Protected backend endpoints
- Request size validation
- Rate limiting
- Document filename allowlisting
- Environment-based secret management

## Current Limitations

- Local Qdrant storage requires single-process access.
- In-memory caching and rate limiting are process-local.
- Qualitative citation validation does not guarantee semantic correctness.
- Cloud deployment requires hosted database, vector storage and model infrastructure.
- Browser research history is not synchronized across devices.
