# FinRAG API Reference

Base URL: http://localhost:8000

Interactive documentation: http://localhost:8000/docs

## Authentication

Protected endpoints require the X-FinRAG-API-Key header.

The frontend handles authentication through server-side API proxies.

## System APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API welcome |
| GET | /health | Backend health |

## Agent APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/v1/agent/ask | Agentic financial research |
| GET | /api/v1/agent/health | Agent readiness |
| GET | /api/v1/agent/capabilities | Supported capabilities |

## Financial APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/v1/financial/health | Financial engine health |
| GET | /api/v1/financial/companies | Supported companies |
| GET | /api/v1/financial/metrics | Financial records |
| GET | /api/v1/financial/summary | Company financial summary |
| GET | /api/v1/financial/ratios | Financial ratios |
| GET | /api/v1/financial/growth | Financial growth |
| GET | /api/v1/financial/history | Historical metrics |
| POST | /api/v1/financial/compare | Company comparison |

## Document APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/v1/documents | Annual report library |
| GET | /api/v1/documents/{filename}/metadata | Document metadata |
| GET | /api/v1/documents/{filename}/pdf | Original PDF |

## RAG APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/v1/rag/ask | Document-grounded research |
| POST | /api/v1/rag/analyze | Query analysis |
| POST | /api/v1/chat | General LLM chat |

## HTTP Status Codes

| Code | Description |
|---|---|
| 200 | Successful request |
| 401 | Missing or invalid API key |
| 404 | Resource not found |
| 413 | Request body too large |
| 422 | Request validation error |
| 429 | Rate limit exceeded |
| 500 | Internal server error |
| 503 | Service unavailable |

Refer to Swagger documentation for exact request and response schemas.
