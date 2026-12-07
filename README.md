# FinRAG

### Agentic AI-Powered Financial Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Next.js](https://img.shields.io/badge/Next.js-16-black)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic_AI-orange)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-blue)
![Qdrant](https://img.shields.io/badge/Qdrant-Vector_Search-red)

## Overview

FinRAG is an agentic financial intelligence platform that transforms corporate annual reports into searchable, evidence-grounded financial insights.

The platform combines multi-agent orchestration, hybrid retrieval-augmented generation, structured financial databases and deterministic financial calculations.

## Key Features

- Multi-agent financial research using LangGraph
- Hybrid semantic and BM25 retrieval
- Reciprocal Rank Fusion and relevance reranking
- Structured financial intelligence engine
- Financial ratio and growth calculations
- Multi-company financial comparison
- Evidence-grounded responses with citations
- Annual report PDF viewer
- Interactive financial dashboards
- Company risk analysis
- Model Context Protocol integration
- Research history and developer console
- API authentication and rate limiting
- Docker containerization
- GitHub Actions continuous integration
- Responsive light and dark themes

## Dataset

| Company | Annual Report |
|---|---|
| TCS | FY 2024-25 |
| Infosys | FY 2024-25 |
| Wipro | FY 2024-25 |
| HCLTech | FY 2025-26 |
| Tech Mahindra | FY 2025-26 |

## Platform Statistics

| Metric | Count |
|---|---:|
| Companies | 5 |
| Annual reports | 5 |
| PDF pages | 2370 |
| Indexed document chunks | 15235 |
| Financial records | 185 |
| Verified financial records | 184 |
| MCP tools | 12 |

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | Next.js, React, TypeScript |
| UI | Tailwind CSS, Shadcn UI |
| Visualization | Recharts |
| Backend | FastAPI, Python, Pydantic |
| Agent Orchestration | LangGraph |
| LLM | Qwen 2.5 7B |
| Embeddings | BGE-M3 |
| Model Runtime | Ollama |
| Database | PostgreSQL, SQLAlchemy |
| Vector Storage | Qdrant |
| Retrieval | BM25, Dense Search, RRF |
| PDF Processing | PyMuPDF, PDFPlumber |
| Integration | Model Context Protocol |
| DevOps | Docker, GitHub Actions |
| Testing | Pytest, Pytest-Cov |

## Architecture

The Next.js frontend communicates with an authenticated FastAPI backend.

A LangGraph supervisor routes requests to financial, research and risk agents. Financial queries use structured PostgreSQL records, while qualitative research uses hybrid retrieval over Qdrant and BM25 indexes.

An evidence validation layer and response guard validate results before returning answers with source citations.

## Application Modules

- Research Workspace
- Financial Overview
- Company Profiles
- Company Comparison
- Annual Report Library
- Research History
- Developer Console
- Application Settings

## Financial Intelligence

- Revenue and net profit analysis
- Return on equity
- Return on assets
- Net profit margin
- Current ratio
- Debt-to-equity ratio
- Historical financial comparisons
- Financial growth analysis

Unsupported financial metrics are explicitly reported as unavailable.

## Example Queries

- What was the revenue of TCS in FY 2024-25?
- Compare TCS and Infosys financial performance.
- What are the major business risks of Wipro?
- Explain the AI initiatives of HCLTech.
- Calculate the net profit margin of Infosys.

## Evaluation

The initial financial benchmark passed all 15 defined test cases.

This result applies to the defined financial benchmark and does not represent overall AI accuracy.

## Local Development

### Prerequisites

- Python 3.12
- Node.js 24
- PostgreSQL 17
- Ollama
- Docker Desktop

### Setup

1. Install backend dependencies from requirements.txt.
2. Configure backend and frontend environment variables.
3. Initialize PostgreSQL and prepare the annual report dataset.
4. Pull Qwen 2.5 7B and BGE-M3 using Ollama.
5. Start the backend using Docker Compose or Uvicorn.
6. Install frontend dependencies using npm install.
7. Start the frontend using npm run dev.

## API Documentation

- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- Swagger: http://localhost:8000/docs
- Health: http://localhost:8000/health

## Security

- Server-side API authentication
- Environment-based credential management
- Request size checks
- Rate limiting
- Document filename allowlisting
- Read-only PDF storage mounts
- Evidence and citation validation

## Deployment Status

Local development and containerization are implemented.
Cloud infrastructure and production deployment are planned.

## Disclaimer

FinRAG is an educational financial research platform.
Its outputs should not be considered professional financial or investment advice.

## Author

**Nuthan K**

Computer Science Engineering | IIIT Dharwad

- Portfolio: https://nuthan.in
- GitHub: https://github.com/NuthanK04
- LinkedIn: https://www.linkedin.com/in/nuthan-k-b9a114317/

## Technical Documentation

- [System Design](docs/architecture/SYSTEM_DESIGN.md)
- [Architecture Diagram](docs/architecture/ARCHITECTURE.md)
- [API Reference](docs/api/API_REFERENCE.md)
