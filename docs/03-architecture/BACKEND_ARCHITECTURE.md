# Backend Architecture

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (FastAPI Modular Monolith) / `PROPOSED` (Internal Layers & Worker Split)  

---

## Simple Explanation

The **backend** is the brain and security guard running on our server using **Python and FastAPI**. Whenever the frontend asks to upload a file, clean columns, or run SQL, the backend checks who the user is, confirms they own that project, validates the input, runs the safe calculation (or sends heavy work to a background worker), and returns structured JSON.

---

## 1. Confirmed Stack & Principles (`CONFIRMED`)

- **Framework:** Python 3.11+ with **FastAPI**
- **Validation & Contracts:** Pydantic v2 schemas for every request and response
- **ORM / Migrations:** SQLAlchemy 2.0 + Alembic (`PROPOSED`)
- **Database:** **Supabase PostgreSQL** (`CONFIRMED` via `ADR-002.1`) storing authentication-related and application metadata.
- **Auth & Authorization:** FastAPI verifies **Supabase access tokens** and enforces application-level authorization (`ADR-006`). Exact JWT signing-key verification/rotation, immediate session-revocation enforcement, and Supabase RLS integration details remain `PENDING` / `PROPOSED`.
- **Analytical Engines:** DuckDB, Pandas, NumPy (kept separate from auth and web request handlers).
- **Modular Monolith:** Domain-grouped modules inside one deployable backend codebase (separate API & worker entrypoints sharing domain logic)

---

## 2. Proposed Backend Directory Structure (`PROPOSED`)

```text
backend/
├── app/
│   ├── main.py                 # FastAPI app factory, CORS, middleware, /health
│   ├── core/
│   │   ├── config.py           # Typed settings loaded from environment
│   │   ├── database.py         # Shared Supabase PostgreSQL pooled engine, lifespan disposal & session management
│   │   ├── security.py         # Supabase access-token verification & authorization dependencies (JWT rotation/revocation PENDING/PROPOSED)
│   │   ├── storage.py          # Storage adapter (LocalStorage / S3Storage)
│   │   ├── logging.py          # Structured JSON logger & correlation IDs
│   │   └── exceptions.py       # Domain exceptions -> standard HTTP error envelope
│   ├── api/
│   │   └── v1/
│   │       └── router.py       # Aggregates versioned domain routers
│   ├── domains/
│   │   ├── auth/               # Supabase token verification, active-session/revocation hooks, recovery & deletion orchestration
│   │   ├── users/              # App user profile, preferences, account deletion (30-day recovery) & security notifications
│   │   ├── workspaces/         # Personal workspace auto-creation & lookup
│   │   ├── projects/           # Project CRUD & history
│   │   ├── datasets/           # Upload, schema metadata, paginated preview, versions
│   │   ├── cleaning/           # Version 2: cleaning ops, preview diff, undo/redo
│   │   ├── queries/            # Version 2: SQL validation, DuckDB execution, saved queries
│   │   ├── eda/                # Version 3: stats, distributions, correlations, auto summary
│   │   ├── visualizations/     # Version 3: chart configs & export
│   │   ├── dashboards/         # Version 4: dashboard CRUD, widgets, filter execution
│   │   ├── reports/            # Version 4: PDF, Excel, CSV generation
│   │   ├── jobs/               # Background job status tracking
│   │   ├── audit/              # Activity & security audit events
│   │   ├── ai/                 # Version 5 (Future): provider adapter & NL-to-SQL
│   │   ├── ml/                 # Version 6 (Future): Scikit-learn training & eval
│   │   └── pipelines/          # Version 7 (Future): DAG definitions & runs
│   └── workers/
│       ├── worker.py           # Worker entrypoint (queue provider DEFERRED per ADR-005: Celery vs. ARQ)
│       └── tasks/              # Async tasks: ingestion, cleaning, EDA, reports, ML
├── alembic/                    # Versioned PostgreSQL schema migrations
├── tests/                      # Unit, integration, isolation, and engine tests
└── pyproject.toml
```

---

## 3. Internal Layering Within Every Domain (`PROPOSED`)

Each domain in `app/domains/<name>/` follows a strict 4-layer separation so business logic stays testable without HTTP coupling:

```mermaid
flowchart LR
    R["router.py (HTTP, Auth Dependency, Pydantic I/O)"] --> S["service.py (Authorization, Business Rules, Orchestration)"]
    S --> REPO["repository.py (PostgreSQL Queries scoped by workspace_id)"]
    S --> ENG["engine / storage (Pandas, DuckDB, S3/Local Adapter)"]
```

1. **`router.py`:** Parses HTTP inputs, injects `current_user` & `current_workspace`, calls `service.py`, returns Pydantic response models. Never contains raw SQL or Pandas logic.
2. **`schemas.py`:** Strict Pydantic input/output models (rejects unknown extra fields where appropriate).
3. **`service.py`:** Verifies resource ownership (`workspace_id == current_workspace.id`), coordinates transactions, enqueues background jobs, writes audit events.
4. **`repository.py` / `models.py`:** SQLAlchemy models and parameterized queries (always filtered by `workspace_id`).

---

## 4. Request Lifecycle & Background Work Separation

- **Fast Synchronous Endpoints (`< 500 ms` `PROPOSED` target, not a guaranteed SLA):**
  - Auth, project CRUD, dataset list, paginated data preview (reading bounded slices from Parquet via DuckDB/PyArrow), saved queries, dashboard load.
- **Asynchronous Background Jobs:**
  - Initial upload parsing & full-column profiling (`analysis_jobs`).
  - Large dataset cleaning transformations creating a new Parquet version.
  - Heavy EDA correlation computations on wide/large datasets.
  - PDF/Excel report rendering.
  - Future ML model training (`Version 6`) and pipeline runs (`Version 7`).
- **SQL Lab Queries (`Version 2`):**
  - Run in an **isolated subprocess / dedicated query worker pool** with a `30s` hard timeout (`PROPOSED`) so slow analytical queries never starve FastAPI's HTTP event loop.

---

## 5. Error Handling & Health Endpoints

- **Health Endpoints:**
  - `GET /health/live` — Confirms FastAPI process is responsive (`200 OK`).
  - `GET /health/ready` — Verifies PostgreSQL connectivity (and Redis/storage when configured).
- **Safe Error Envelope:** Every exception maps to a consistent JSON structure with a human-readable `message`, machine `code`, and `request_id`—never returning Python tracebacks, SQL strings, or filesystem paths in production responses.

---

## Related Documents

- [System Architecture](./SYSTEM_ARCHITECTURE.md)
- [API Design](./API_DESIGN.md)
- [Authorization Design](../05-security/AUTHORIZATION_DESIGN.md)
- [SQL Engine Design](../04-database-and-data/SQL_ENGINE_DESIGN.md)
