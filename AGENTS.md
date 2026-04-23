# Agentic RAG - Project Documentation for Agents

This document provides essential information for AI agents to understand the project structure, development workflow, and coding standards.

## 🚀 Quick Start & Commands

The project uses a standard FastAPI setup.

- **Install dependencies**: `pip install -r requirements.txt`
- **Run development server**: `uvicorn app.main:app --reload`
- **Test (Pytest)**: `pytest` (Tests folder is current empty)
- **Lint/Format**: Recommended tools are `ruff`, `mypy`.

## 🏗️ Architecture & Structure

The project follows a modular, layered architecture with a strong emphasis on Dependency Injection (DI) and separation of concerns.

### Project Layout

- `app/`: Main application package
  - `api/v1/`: HTTP interface layer (Routers/Endpoints)
  - `core/`: Global configuration, security, and constants
  - `dependencies/`: FastAPI dependencies (e.g., Database sessions)
  - `domains/`: Core business logic (Crawler, Processor, Query)
  - `infrastructure/`: External service integrations (e.g., Google Gemma/Gemini)
- `tests/`: Project tests

### Internal APIs & Logic Flow

1. **Request** enters via `app/api/v1/endpoints`.
2. **Dependencies** (e.g., DB session) are injected.
3. **Domain Logic** in `app/domains/` handles processing.
4. **Infrastructure** layer interacts with DB (PostgreSQL + pgvector) or LLM (Google Gemma).
5. **Response** is returned using Pydantic schemas.

### Database Schema

- Uses **PostgreSQL** with `pgvector` for vector storage.
- **SQLModel** is used as the ORM.

## 🛠️ Code Style & Conventions

- **Typing**: Use Python type hints for all function arguments and return types.
- **Data Validation**: Use **Pydantic** models (Schemas) for all request/response data.
- **Database Models**: Use **SQLModel** classes.
- **Naming**: `snake_case` for variables, functions, and files; `PascalCase` for classes.
- **Async**: Prefer `async def` for I/O bound operations (API endpoints, DB calls).
- **Error Handling**: Use custom exceptions or FastAPI's `HTTPException`.

## 📊 Architecture Workflow Diagram

```mermaid
graph TD
    User([User/Client]) -->|REST API| API[app/api/v1]
    API -->|DI: get_db| DB_Dep[app/dependencies/database]
    API -->|Calls| Domains[app/domains]

    subgraph Domains
        Crawler[Crawler]
        Processor[Processor]
        Query[Query/LangGraph]
    end

    Domains -->|Uses| Infra[app/infrastructure]
    Infra -->|LLM| Gemma[Google Gemma 4]

    DB_Dep -->|ORM| SQLModel[SQLModel/pgvector]
    SQLModel -->|Persist/Search| Postgres[(PostgreSQL)]

    Domains -->|Read/Write| Postgres
```

---

_Note: This documentation is intended for AI agents to quickly onboard and maintain consistency._

