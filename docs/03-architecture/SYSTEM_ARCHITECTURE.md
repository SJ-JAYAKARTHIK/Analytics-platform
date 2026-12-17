# System Architecture

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Modular Monolith & Core Stack) / `PROPOSED` (Worker & Queue Details)  
**Consolidated From:** Root `docs/SYSTEM_ARCHITECTURE.md` (updated for `frontend/src/` structure, single-user personal workspace scope, and DuckDB concurrency isolation)

---

## Simple Explanation

Think of the platform like a well-organized restaurant:
- **Frontend (Next.js)** is the dining room where users click buttons, see tables, and interact with charts—and also serves as the **SSR session gateway** to FastAPI using Supabase SSR cookies. It never touches raw kitchen equipment or holds database/admin keys.
- **Supabase Auth** is the identity guard verifying sign-ups, logins, password hashing, and session management.
- **Backend API (FastAPI)** is the head manager taking requests from the Next.js gateway, verifying Supabase access tokens, checking workspace ownership (`ADR-006`), and enforcing safety rules.
- **Supabase PostgreSQL** is the filing cabinet storing authentication-related records (`auth.*`) and application metadata (`public.*`—accounts, projects, dataset metadata, saved queries, and dashboards).
- **Object Storage** is the cold storage room keeping original uploaded CSV/Excel/JSON files untouched alongside derived cleaned Parquet files.
- **Workers + DuckDB / Pandas / NumPy** are the kitchen chefs doing heavy cooking (parsing, cleaning, SQL queries, statistics) in separate rooms so the front desk never freezes.

---

## 1. Architecture Goals (`CONFIRMED`)

- **Modular Monolith First:** Keep frontend, API, processing workers, database, and storage clearly separated without premature microservices.
- **Strict Security Boundaries:** Frontend contains zero database credentials or secret API keys; backend validates every request and enforces ownership on every resource boundary.
- **Immutable Originals & Traceable Versions:** Never overwrite raw uploaded datasets; store derived versions separately.
- **Metadata vs. Analytical Data Separation:** Store structured metadata in PostgreSQL and large dataset bytes/analytical files in Object Storage.
- **Non-Blocking Heavy Workloads:** Run large uploads, profiling, cleaning, EDA, reports, and future ML training asynchronously outside normal web request handlers.
- **Future Extensibility:** Reserve clean module seams for Versions 5–7 (AI Analyst, ML Lab, Data Pipelines) without overcomplicating Version 1.

---

## 2. High-Level Architecture Diagram

```mermaid
flowchart TD
    U["User Browser"] --> FE["Frontend & Gateway: Next.js + Supabase SSR (Secure Cookies & Refresh)"]
    FE --> SA["Supabase Auth (Identity, Password Hashing, Sessions)"]
    SA --> PG["Supabase PostgreSQL (Auth Data + App Metadata, Workspaces, Dashboards, Jobs)"]
    FE --> API["Backend API: Python FastAPI (Token Verification + AuthZ)"]
    API --> AUTH["Verify Supabase Access Token & Workspace Ownership (ADR-006)"]
    API --> PG
    API --> OBJ["Object Storage (Local Dev / S3-Compatible)"]
    API --> Q["Job Queue (Redis + Celery / ARQ - Proposed)"]
    Q --> W["Isolated Worker Processes (Separate Analytics Processing)"]
    W --> ENG["DuckDB + Pandas + NumPy"]
    W --> RPT["Report Generator (PDF / Excel / CSV)"]
    W --> ML["Scikit-learn (Version 6 - Future)"]
    W --> OBJ
    W --> PG
    API --> AI["AI Provider Adapter (Version 5 - Future)"]
    AI --> API
```

---

## 3. Technology Stack Matrix

| Layer | Technology | Decision Status | Responsibility |
|---|---|---|---|
| **Frontend & Gateway** | Next.js (App Router, Supabase SSR), React, TypeScript, Tailwind CSS, ESLint, `src/` directory | `CONFIRMED` | Public pages, auth UI, SSR secure cookie & session refresh, gateway to FastAPI, interactive workspace UI |
| **Authentication** | Supabase Auth (`ADR-002.1`) | `CONFIRMED` | User authentication, password hashing, session/recovery flows, token issuance |
| **Visualization** | Plotly (`plotly.js` / `react-plotly.js`) | `CONFIRMED` | Interactive Bar, Line, Pie, Scatter, Histogram, Donut, Area, Box Plot, and Heatmap charts & EDA visuals |
| **Backend API** | Python 3.11+, FastAPI, Pydantic | `CONFIRMED` | Verifies Supabase access tokens, enforces application-level authorization (`ADR-006`), business rules, validation, REST endpoints |
| **Metadata & Auth DB** | Supabase PostgreSQL (`ADR-002.1`) | `CONFIRMED` | Authentication-related data (`auth.*`) and application metadata (`public.*`: user profiles, personal workspaces, projects, dataset metadata, versions, dashboards, audit events) |
| **SQL Engine** | DuckDB (isolated execution contexts) | `CONFIRMED` | Fast analytical SQL over stored CSV/Parquet/JSON dataset versions |
| **Data Processing** | Pandas, NumPy | `CONFIRMED` | Profiling, data cleaning transformations, descriptive statistics, correlations |
| **Machine Learning** | Scikit-learn (`Version 6`) | `CONFIRMED` (Future) | Regression, classification, clustering, evaluation metrics |
| **File Storage** | Local filesystem (early dev) → S3-compatible object storage (cloud) | `CONFIRMED` | Immutable original uploads, derived Parquet versions, exported reports |
| **Background Jobs** | Redis + Celery (or ARQ `PROPOSED` alternative) | `PROPOSED` | Async profiling, cleaning jobs, heavy EDA, report generation, future ML/pipelines |
| **Packaging** | Native Windows (`Python 3.12 venv` + `Node.js`) for local dev; Docker/containers for staging & production | `CONFIRMED` | Reproducible local dev without Docker Desktop/WSL2; containerized cloud runtime |

*(See [Architecture Decisions](./ARCHITECTURE_DECISIONS.md) for formal evaluations and alternatives.)*

---

## 4. Application Boundaries (`CONFIRMED`)

### 4.1 Frontend & Gateway (`frontend/src/`)
- Renders public pages, authentication screens, and the authenticated workspace.
- Integrates with **Supabase Auth** via **Supabase SSR** (secure cookies and session refresh) and acts as the **gateway to FastAPI** (`ADR-002.1` `CONFIRMED`).
- Never connects directly to DuckDB, S3, or third-party AI APIs, and never exposes server-only Supabase service-role secrets.

### 4.2 Backend (`backend/app/`)
Organized cleanly by domain (modular monolith):
- `auth`, `users`, `workspaces`, `projects`, `datasets`, `cleaning`, `queries`, `eda`, `visualizations`, `dashboards`, `reports`, `jobs`, `audit`, plus future `ai`, `ml`, `pipelines`.
- Verifies incoming Supabase access tokens and enforces application-level authorization (`ADR-006`).
- Keeps analytics processing separate inside isolated worker/subprocess contexts (`ADR-004`).

### 4.3 Analytical & Storage Layer
- Original uploads stored under randomized non-guessable keys in Object Storage.
- Derived cleaned versions materialized as typed **Parquet** files (`PROPOSED`) for fast columnar DuckDB SQL and Pandas EDA reads.
- PostgreSQL tracks dataset schemas, version lineage, job state, saved queries, dashboards, and audit logs.

---

## 5. End-to-End Data Flow: Upload → Clean → Query → Visualize

```mermaid
sequenceDiagram
    participant U as User Browser
    participant FE as Next.js Frontend
    participant API as FastAPI API
    participant OBJ as Object Storage
    participant PG as PostgreSQL
    participant W as Worker (Pandas/DuckDB)

    U->>FE: Upload CSV / XLSX / JSON (via Next.js SSR Gateway)
    FE->>API: POST /api/v1/projects/{id}/datasets/upload (Supabase Access Token)
    API->>API: Verify Supabase token, project ownership, MIME/size
    API->>OBJ: Save immutable original file (random key)
    API->>PG: Create dataset + v1 + stored_file + analysis_job (queued)
    API-->>FE: 202 Accepted (dataset_id, job_id)
    W->>OBJ: Stream original file
    W->>W: Validate parse, convert analytical copy, profile columns
    W->>OBJ: Save analytical Parquet copy
    W->>PG: Save dataset_columns + update dataset ready
    FE->>API: Poll job status / fetch paginated preview
    API-->>FE: Paginated rows + schema metadata
```

---

## 6. DuckDB Concurrency & Isolation Evaluation (`PROPOSED`)

**Problem:** DuckDB is an embedded in-process analytical database. Running DuckDB directly inside FastAPI's async HTTP worker event loop introduces major risks:
1. A slow multi-second SQL query blocks the web server thread/loop for all other users.
2. DuckDB's C++ memory allocations can exceed container RAM if concurrent users execute heavy joins simultaneously.
3. A single persistent `.duckdb` file allows only one writer process at a time, causing lock contention across web/worker processes.

**Recommended Architecture (`PROPOSED`):**
- **No shared mutable `.duckdb` file** for user queries.
- Execute each analytical SQL query inside an **ephemeral in-memory DuckDB connection** running inside an **isolated worker context / bounded subprocess** (with OS/worker process isolation).
- Query directly over immutable project-scoped Parquet/CSV/JSON files (resolved server-side to authorized storage paths/views).
- Enforce per-connection DuckDB guardrails: `SET memory_limit`, `SET threads`, `SET enable_external_access = false`, read-only AST validation, and hard statement timeout (`30s` default `PROPOSED`).

*(Full details in [SQL Engine Design](../04-database-and-data/SQL_ENGINE_DESIGN.md) and ADR-004 in [Architecture Decisions](./ARCHITECTURE_DECISIONS.md).)*

---

## 7. Security & Reliability Guardrails Summary

- **Authorization:** Every endpoint verifies authenticated user + personal workspace/project ownership before touching any file or query.
- **Secrets:** Managed via environment variables / cloud secrets manager; never stored in frontend or Git.
- **Resource Limits:** Upload size caps, preview pagination caps, SQL row & timeout caps, and worker concurrency caps.
- **Observability:** Structured JSON logs with correlation IDs; raw dataset rows and secrets redacted from logs.

---

## Related Documents

- [Frontend Architecture](./FRONTEND_ARCHITECTURE.md)
- [Backend Architecture](./BACKEND_ARCHITECTURE.md)
- [API Design](./API_DESIGN.md)
- [Architecture Decisions](./ARCHITECTURE_DECISIONS.md)
- [Database Design](../04-database-and-data/DATABASE_DESIGN.md)
