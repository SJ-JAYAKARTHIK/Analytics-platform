# Analytics Platform

> **Working Name:** Analytics Platform (`PENDING` final product name)  
> **Current Stage:** Phase 1 Foundation Complete — Pre-Phase 2 (`Version 1`)

A unified, beginner-friendly **Data Analytics & Intelligence Platform** designed to guide students, analysts, data scientists, and business professionals through the complete data workflow:

**Upload → Understand → Clean → Query → Analyze → Visualize → Report → Predict**

---

## Architecture & Technology Stack

- **Frontend & Gateway:** Next.js (App Router, `src/` structure, Supabase SSR), React, TypeScript, Tailwind CSS, ESLint, Plotly
- **Authentication:** Supabase Auth (`ADR-002.1` — Next.js SSR cookies/refresh + gateway to FastAPI)
- **Backend API:** Python 3.12+ (native Windows virtual environment), FastAPI (Modular Monolith — verifies Supabase access tokens & enforces workspace authorization)
- **Analytics & Data Engine:** DuckDB (isolated execution), Pandas, NumPy (kept separate from auth/web path)
- **Auth & Metadata Database:** Supabase PostgreSQL (`ADR-002.1`)
- **File Storage:** Local storage (early development) → S3-compatible object storage (cloud)
- **Future Intelligence (`Versions 5–7`):** AI Data Analyst, Machine Learning Lab (Scikit-learn), Data Pipelines

---

## Documentation Index

Start with the **[Complete Documentation Index](./docs/README.md)** or jump directly to the core planning guides:

| Category | Key Documents |
|---|---|
| **Start Here** | [`docs/09-quality-and-planning/PROJECT_CONTEXT.md`](./docs/09-quality-and-planning/PROJECT_CONTEXT.md) — Snapshot, confirmed/proposed decisions, and open approvals |
| **Product & Scope** | [`docs/01-product/PRODUCT_VISION.md`](./docs/01-product/PRODUCT_VISION.md) · [`PRODUCT_REQUIREMENTS.md`](./docs/01-product/PRODUCT_REQUIREMENTS.md) · [`FEATURE_CATALOGUE.md`](./docs/01-product/FEATURE_CATALOGUE.md) · [`RELEASE_PLAN.md`](./docs/01-product/RELEASE_PLAN.md) |
| **UI/UX & Design** | [`docs/02-design/DESIGN_SYSTEM.md`](./docs/02-design/DESIGN_SYSTEM.md) · [`INFORMATION_ARCHITECTURE.md`](./docs/02-design/INFORMATION_ARCHITECTURE.md) · [`UI_UX_SPECIFICATIONS.md`](./docs/02-design/UI_UX_SPECIFICATIONS.md) |
| **Architecture** | [`docs/03-architecture/SYSTEM_ARCHITECTURE.md`](./docs/03-architecture/SYSTEM_ARCHITECTURE.md) · [`FRONTEND_ARCHITECTURE.md`](./docs/03-architecture/FRONTEND_ARCHITECTURE.md) · [`BACKEND_ARCHITECTURE.md`](./docs/03-architecture/BACKEND_ARCHITECTURE.md) · [`API_DESIGN.md`](./docs/03-architecture/API_DESIGN.md) · [`ARCHITECTURE_DECISIONS.md`](./docs/03-architecture/ARCHITECTURE_DECISIONS.md) |
| **Database & Data** | [`docs/04-database-and-data/DATABASE_DESIGN.md`](./docs/04-database-and-data/DATABASE_DESIGN.md) · [`DATA_INGESTION.md`](./docs/04-database-and-data/DATA_INGESTION.md) · [`SQL_ENGINE_DESIGN.md`](./docs/04-database-and-data/SQL_ENGINE_DESIGN.md) · [`DATA_VERSIONING.md`](./docs/04-database-and-data/DATA_VERSIONING.md) |
| **Security & Privacy** | [`docs/05-security/SECURITY_REQUIREMENTS.md`](./docs/05-security/SECURITY_REQUIREMENTS.md) · [`AUTHENTICATION_DESIGN.md`](./docs/05-security/AUTHENTICATION_DESIGN.md) · [`AUTHORIZATION_DESIGN.md`](./docs/05-security/AUTHORIZATION_DESIGN.md) |
| **Analytics Engines** | [`docs/06-analytics/DATA_CLEANING_ENGINE.md`](./docs/06-analytics/DATA_CLEANING_ENGINE.md) · [`EDA_ENGINE.md`](./docs/06-analytics/EDA_ENGINE.md) · [`VISUALIZATION_ENGINE.md`](./docs/06-analytics/VISUALIZATION_ENGINE.md) · [`DASHBOARD_DESIGN.md`](./docs/06-analytics/DASHBOARD_DESIGN.md) · [`REPORTING_DESIGN.md`](./docs/06-analytics/REPORTING_DESIGN.md) |
| **Future Modules (V5–V7)** | [`docs/07-future-intelligence/AI_ANALYST_ARCHITECTURE.md`](./docs/07-future-intelligence/AI_ANALYST_ARCHITECTURE.md) · [`MACHINE_LEARNING_ARCHITECTURE.md`](./docs/07-future-intelligence/MACHINE_LEARNING_ARCHITECTURE.md) · [`DATA_PIPELINE_ARCHITECTURE.md`](./docs/07-future-intelligence/DATA_PIPELINE_ARCHITECTURE.md) |
| **Infrastructure** | [`docs/08-infrastructure/DEPLOYMENT_ARCHITECTURE.md`](./docs/08-infrastructure/DEPLOYMENT_ARCHITECTURE.md) · [`SCALABILITY_PLAN.md`](./docs/08-infrastructure/SCALABILITY_PLAN.md) · [`BACKUP_AND_RECOVERY.md`](./docs/08-infrastructure/BACKUP_AND_RECOVERY.md) |
| **Quality & Planning** | [`docs/09-quality-and-planning/TESTING_STRATEGY.md`](./docs/09-quality-and-planning/TESTING_STRATEGY.md) · [`ACCEPTANCE_CRITERIA.md`](./docs/09-quality-and-planning/ACCEPTANCE_CRITERIA.md) · [`DEVELOPMENT_ROADMAP.md`](./docs/09-quality-and-planning/DEVELOPMENT_ROADMAP.md) · [`IMPLEMENTATION_PHASES.md`](./docs/09-quality-and-planning/IMPLEMENTATION_PHASES.md) · [`IMPLEMENTATION_PROGRESS.md`](./docs/09-quality-and-planning/IMPLEMENTATION_PROGRESS.md) |

---

## Current Status

- **Phase 0 — Documentation Package:** Complete 9-section technical documentation package, consistency audit, and 17-phase implementation roadmap (`IMPLEMENTATION_PHASES.md` & `IMPLEMENTATION_PROGRESS.md`) created under `docs/`.
- **Phase 1 — Project Foundation & Native Windows Environment (`COMPLETED`):**
  - `frontend/` scaffolded (`Next.js 16.5.2` App Router, React 19, TypeScript `strict: true`, Tailwind CSS, ESLint, Vitest + React Testing Library, `Inter` & `JetBrains Mono` tokens, typed public config, root `loading.tsx`/`error.tsx`).
  - `backend/` scaffolded (`Python 3.12.10` in `backend/.venv`, FastAPI modular monolith skeleton, `core/config.py`, `core/logging.py`, `core/exceptions.py`, `core/database.py`, `/health/live`, `/health/ready`, empty domain packages, Alembic config, `ruff`, `mypy`, `pytest`).
  - `.env.example` aligned with `ADR-002.1` and `ADR-005` (`DEC-001`).

---

## Local Development (Native Windows)

No Docker Desktop or WSL2/Ubuntu is required for local Phase 1 development.

### 1. Backend API (`FastAPI` + `Python 3.12`)
```powershell
cd backend
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```
- Health checks: `http://127.0.0.1:8000/health/live` and `http://127.0.0.1:8000/health/ready`
- Backend QA:
  ```powershell
  .\.venv\Scripts\pytest.exe
  .\.venv\Scripts\ruff.exe check app tests alembic
  .\.venv\Scripts\mypy.exe app tests
  ```

### 2. Frontend (`Next.js` + `Node.js`)
```powershell
cd frontend
npm run dev
```
- App shell: `http://localhost:3000`
- Frontend QA:
  ```powershell
  npm run lint
  npm run typecheck
  npm test
  npm run build
  ```

---

## Prerequisites (For Upcoming Implementation)

- **Git** (`2.51.2+`)
- **Node.js** (`v24+`) & **npm** (for Next.js frontend)
- **Python 3.12+** using virtual environments (`py -3.12 -m venv backend/.venv` on native Windows; existing Python 3.9.6 preserved)
- **Hosted Supabase Dev Project** (Supabase Auth & Supabase PostgreSQL — Docker Desktop and WSL2/Ubuntu are intentionally skipped for native Windows local development)

---

## Security & Privacy Rules

1. **Never commit `.env` files, passwords, or API keys.** Use `.env.example` as a reference template only.
2. **Never commit real private datasets.** `.gitignore` blocks `.csv`, `.xlsx`, `.parquet`, `.duckdb`, `uploads/`, and `storage/`.
3. **Follow the release plan step by step.** Verify acceptance criteria and automated tests at each checkpoint before moving forward.
