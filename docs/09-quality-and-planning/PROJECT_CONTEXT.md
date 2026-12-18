# Project Context & Decision Register

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Current Stage:** Product Planning & System Design (Pre-Implementation)  
**Last Updated:** 2026-12-16

---

## Simple Explanation

This is the **"Start Here" cheat sheet** for the entire project. It summarizes what we are building, what is strictly out of scope, which technology choices are already locked in vs. recommended or deferred, and exactly which approvals are needed before each implementation step—so we can start scaffolding cleanly without waiting on choices that belong to later versions.

---

## 1. Snapshot at a Glance

- **Product Goal:** A beginner-friendly yet genuinely capable Data Analytics & Intelligence Platform supporting `Upload → Understand → Clean → Query → Analyze → Visualize → Report → Predict`.
- **Target Audience:** Students, data analysts, data scientists, and business professionals.
- **Visual Identity & Themes (`CONFIRMED`):** Light theme is the default; **Light**, **Dark**, and **System** theme preferences are supported and saved in User Settings. Core light palette uses `#315CEB` primary, `#7057D9` secondary, `#F7F9FC` background, `#FFFFFF` surface, `Inter` + `JetBrains Mono`, `248px`/`72px` collapsible sidebar, `64px` top bar (dark-mode color tokens are `PROPOSED — Pending User Approval` in [DESIGN_SYSTEM.md](../02-design/DESIGN_SYSTEM.md)).
- **Strict Scope Exclusions (`CONFIRMED`):** No Pricing page, no billing/subscriptions, no Team/Member management, no organization invitations, no enterprise admin dashboards, no complex RBAC, no marketplace, no social/gamification features.

---

## 2. Technology & Architecture Decision Register

### 2.1 Confirmed Technologies & Architecture (`CONFIRMED`)
- **Frontend Stack:** Next.js (App Router), React, TypeScript, Tailwind CSS, ESLint, `src/` directory structure.
- **Visualization Library:** Plotly (Versions 3–4+).
- **Backend Stack:** Python 3.12+ (native Windows virtual environments for local dev; existing Python 3.9.6 preserved), FastAPI, modular monolith architecture with separate domain modules and **no microservices** (`ADR-001`).
- **Database & Auth (`ADR-002.1` — `CONFIRMED`):** **Supabase Auth** manages authentication (and password hashing); **Supabase PostgreSQL** stores authentication-related and application metadata/structured records.
- **Authentication Gateway & Token Flow (`ADR-002.1` — `CONFIRMED`):** **Next.js** uses **Supabase SSR** integration, secure cookies, and session refresh, and acts as the **gateway to FastAPI**. **FastAPI** verifies Supabase access tokens and enforces application-level authorization (`ADR-006`). Analytics processing remains separate.
- **Long-Term Provider Strategy (`ADR-002.1` — `CONFIRMED`):** Keep **Supabase Auth** and **Supabase PostgreSQL** as preferred long-term providers; scale compute, storage, and database capacity as necessary; optimize database performance and scale analytics workers independently.
- **Data & Analytics Engines:** DuckDB (analytical SQL), Pandas, NumPy; Scikit-learn for future Machine Learning Lab (Version 6).
- **File Storage Direction:** Local storage during early development; S3-compatible object storage for cloud deployment.
- **Infrastructure:** Native Windows (`Python 3.12 venv` + `Node.js`, with Docker Desktop and WSL2/Ubuntu skipped for local development per owner decision); cloud/container deployment for staging and production (`DEC-016`).
- **Workspace & Isolation Model (`ADR-006`):** Single-owner personal workspace per user with mandatory server-side ownership verification on projects, datasets, uploaded files, SQL queries, dashboards, reports, and all other user-owned resources (never trusting a browser-supplied `workspace_id`).
- **Data Safety Principle:** Original uploaded files remain preserved unchanged alongside derived dataset versions.
- **Canonical Dataset & Job Statuses (`CONFIRMED`):**
  - Dataset statuses: `uploaded`, `queued`, `processing`, `ready`, `failed`.
  - Analysis job statuses: `queued`, `running`, `succeeded`, `failed`, `cancelled`.
  - Friendly UI labels may differ, but must map directly to these canonical values.
- **Dataset Management & Initial File Formats (`CONFIRMED`):** Initial supported formats are **CSV**, **XLSX**, and **JSON** (legacy `.xls` is `DEFERRED`, not permanently excluded). Required dataset management capabilities: preview datasets, rename datasets, download original files, delete datasets, display upload/processing statuses, and preserve the original uploaded file unchanged.
- **Version 2 Data Cleaning Scope (`CONFIRMED`):** Includes seven essential operations — (1) handle missing values, (2) remove duplicate rows, (3) change column data types, (4) rename columns, (5) remove unwanted columns, (6) filter rows, and (7) clean text values — with before/after preview and undo/redo. Advanced cleaning operations (e.g., outlier handling, split/merge columns) remain planned for later development (`DEFERRED`), not permanently removed.
- **Version 3 Visualization Chart Types (`CONFIRMED`):** All nine chart types are in approved Version 3 scope (built incrementally with a beginner-friendly interface): **Bar**, **Line**, **Pie**, **Scatter**, **Histogram**, **Donut**, **Area**, **Box Plot**, and **Heatmap**.
- **Theme Preferences (`CONFIRMED`):** Support **Light** (default), **Dark**, and **System** themes saved in User Settings.
- **Navigation & Gradual Feature Introduction (`CONFIRMED`):** Future features remain documented in the product scope and roadmap and are never permanently deleted. Navigation sections are introduced gradually as their implementation stage approaches; never create unfinished functional pages or misleading active controls.
- **Initial Authentication & Security Policies (`CONFIRMED` via `ADR-002.1`):** Register with name, email, and password; login with email and password; **Google OAuth** and **GitHub OAuth** sign-up/sign-in (`Phase 2`); Supabase-managed password hashing; minimum **12-character** password length and support for passwords of **at least 128 characters** (without silent truncation); logout; change password requiring **current-password verification** and **revoking all other active sessions while safely preserving the current session**; forgot-password and reset-password; **Active Sessions management** in User Settings (individual session revocation and sign-out of all other devices); **30-day account deletion recovery period**; lost-email recovery supporting **normal email recovery**, **trusted authenticated-device recovery**, and **future manual support-assisted recovery** (`DEFERRED`); and appropriate **security notifications**. Email verification on sign-up remains `DEFERRED` (not permanently excluded) until an email delivery service is selected and configured.
- **Phase 2 Operational Auth & Provisioning Decisions (`CONFIRMED`):** 1-hour (`60 min`) access-token expiry and `10-second` refresh-token reuse interval with rotation on Supabase Free (no configurable idle/absolute limits assumed); **Option 3B** app-managed session revocation in `public.*`; **ES256** JWKS token verification (`SUPABASE_JWKS_URL`); **Strict PostgREST RLS Deny-All** on `public.*` tables; **backend-managed user provisioning** (no `auth.users` DB triggers); and minimal protected `/app/overview` route in Phase 2 (deferring full App Shell & User Settings UI to Phase 3).

### 2.2 Proposed Technologies & Designs (`PROPOSED` — Recommended for Approval)
1. **Backend Data & Schema Libraries:** Pydantic v2 (validation), SQLAlchemy 2.0 + Alembic (ORM & migrations), Lucide React (UI icons).
2. **Authentication Operational Specs (`PENDING` / `PROPOSED` under confirmed `ADR-002.1`):** Exact session expiry and refresh settings, immediate session-revocation enforcement strategy, JWT signing-key verification and rotation procedure, Supabase RLS policies and FastAPI authorization integration details, and account deletion cleanup/retry and backup-deletion handling (see [Authentication Design](../05-security/AUTHENTICATION_DESIGN.md)).
3. **Analytical Storage Format (`ADR-003` — recommended for approval):** Keep original uploads unchanged and write atomic derived **Parquet** snapshots (`pyarrow`) behind a unified local/S3 storage abstraction, validating types, never exposing incomplete snapshots, and cleaning up unused snapshots safely.
4. **DuckDB Execution & Concurrency (`ADR-004`):** Execute user SQL queries in isolated worker processes or subprocesses with per-user dataset authorization, SQL AST validation (`sqlglot`), no unrestricted filesystem/network access, OS-level resource restrictions, CPU/memory/time/result-size limits, process termination on timeout, temporary-file cleanup, and provisional limits (`30s` timeout, `512 MB` memory limit) to be validated by testing. *(Note: SQL validation and DuckDB settings alone do not guarantee complete isolation.)*
5. **Version 1 Upload Limits:** `50 MB` maximum file size and `1,000,000` rows / `500` columns initial bounds.

### 2.3 Deferred Technology Selections (`DEFERRED` Until Relevant Milestone)
1. **Background Job Queue (`ADR-005`):** Do **not** add Redis or a background queue during initial scaffolding. Evaluate **Celery** vs. **ARQ** (comparing reliability, CPU/async execution fit, retries, progress tracking, and operational complexity) when durable async jobs are needed for ingestion, profiling, cleaning, and reporting.
2. **SQL Editor Component (`ADR-007`):** **CodeMirror 6** is the current recommended candidate, with final selection and dependency installation deferred until Version 2 SQL Lab implementation.
3. **Email Provider & Delivery Configuration (`PENDING`), Email Verification (`DEFERRED`), & Manual Support Recovery (`DEFERRED`):** Selecting a transactional email / custom SMTP provider for Supabase Auth emails and security notifications is `PENDING` before staging/production auth. Email verification on sign-up and manual support-assisted lost-email recovery remain `DEFERRED` (not permanently excluded).
4. **Legacy `.xls` Support (`DEFERRED`):** Initial release supports `.csv`, `.xlsx`, and `.json`; legacy `.xls` support is deferred, not permanently excluded.
5. **Advanced Data Cleaning Operations (`DEFERRED`):** Outlier handling, column splitting/merging, and other advanced transformations remain planned for later development beyond the seven essential Version 2 operations.
6. **AI LLM Provider, Privacy Terms & Python Sandbox Runtime:** Deferred to Version 5 (AI Data Analyst).
7. **Cloud Hosting Provider, Region & Managed S3 Vendor:** Deferred until staging/cloud deployment setup.

### 2.4 Decision Register (`PROPOSED`, `PENDING` & `DEFERRED` Items)

> [!IMPORTANT]
> Items marked `PROPOSED`, `PENDING`, or `DEFERRED` below are **not** silently approved. Where owner approval is required (`Yes`), the project owner must confirm the choice by the listed **Latest Phase** before that phase's affected work begins.

| Decision ID | Topic | Current Status | Existing Decision or Proposal | Recommended Resolution | Reason | Owner Approval Required? | Latest Phase to Resolve |
|---|---|---|---|---|---|---|---|
| `DEC-001` | `.env.example` & env schema alignment (`ADR-002.1` / `ADR-005`) | `CONFIRMED` | Updated `.env.example`, frontend public config, and backend settings for Supabase SSR/JWKS | Use `NEXT_PUBLIC_SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY`, `BACKEND_INTERNAL_URL`, `SUPABASE_URL`, `SUPABASE_SECRET_KEY`, `SUPABASE_JWKS_URL`, `DATABASE_URL`, `FRONTEND_URL` (omitting `REDIS_URL` until `ADR-005`) | Aligns developer setup with Supabase publishable/secret keys, `ADR-002.1`, and `ADR-005` | No *(follows approved ADRs)* | `Phase 1` *(base)* / `Phase 2` *(keys)* |
| `DEC-002` | Exact access-token & refresh-token configuration | `CONFIRMED` | Supabase Auth manages tokens (`ADR-002.1`) on Supabase Free | Keep existing `1-hour` (`60 min`) access-token expiry and `10-second` refresh-token reuse interval with refresh token rotation; do not assume configurable idle or absolute session limits on Supabase Free | Aligns session behavior strictly with verified Supabase Free controls | Yes | `Phase 2` |
| `DEC-003` | Immediate session-revocation enforcement & exact behavior | `CONFIRMED` | Password change / Active Sessions / deletion must revoke target sessions (`CONFIRMED` goal) | **Option 3B — App-managed session revocation:** track app-issued session/revocation records and `tokens_valid_after` + `public.users.status` in `public.*` and enforce on every FastAPI request (external dashboard-only revocations remain bounded by the 1-hour JWT TTL) | Provides immediate revocation for backend/gateway-managed actions without relying on unsupported Supabase REST APIs or mutating `auth.*` | Yes | `Phase 2` |
| `DEC-004` | JWT signing-key verification & rotation procedure | `CONFIRMED` | FastAPI verifies Supabase access tokens (`ADR-002.1`) | Verify current **ES256** asymmetric Supabase public keys via **JWKS** (`SUPABASE_JWKS_URL`) with cached keyset + `kid`-based zero-downtime key rotation refresh | Avoids sharing static symmetric secrets across services and enables safe key rotation | Yes | `Phase 2` |
| `DEC-005` | Supabase RLS policies & FastAPI authorization boundaries | `CONFIRMED` | FastAPI enforces `ADR-006` `workspace_id` ownership; backend-managed provisioning | **Strict PostgREST RLS Deny-All** on all `public.*` application tables (blocking direct `anon`/`authenticated` PostgREST access), **backend-managed user provisioning** (no `auth.users` triggers), and routing all app data calls through Next.js → FastAPI | Prevents direct PostgREST access from bypassing FastAPI authorization and keeps provisioning deterministic in backend services | Yes | `Phase 2` |
| `DEC-006` | Dark theme color tokens | `PROPOSED` | Light default + Dark + System (`CONFIRMED`); dark palette tokens drafted in `DESIGN_SYSTEM.md` §2.4 | Approve drafted WCAG 2.1 AA dark tokens (`#0B1120` bg, `#111827` surface, `#4F75F5` primary) & dark Plotly palette | Enables consistent Light/Dark/System implementation in User Settings & Plotly | Yes | `Phase 3` |
| `DEC-007` | Overview & Projects/Datasets UI layout defaults | `PENDING` / `PROPOSED` | Drafted card/table structure in `UI_UX_SPECIFICATIONS.md` | Use 4-KPI top row + quick actions + recent list on Overview; card/table toggle on Projects & table default on Datasets | Beginner-friendly scannability without visual clutter | No *(reviewable in Phase 3–4)* | `Phase 3` (`Overview`) / `Phase 4` (`Projects`) |
| `DEC-008` | `ADR-003` Parquet snapshots, `StorageAdapter` & V1 upload bounds | `PROPOSED` | Immutable original + ZSTD Parquet (`pyarrow`), local → S3 `StorageAdapter`, `50 MB` / `1M` rows / `500` cols | Approve `ADR-003` Parquet snapshot design and provisional V1 limits (`50 MB`, `1,000,000` rows, `500` cols) | Prevents repeated raw CSV/XLSX/JSON parsing and protects worker RAM/disk | Yes | `Phase 5` |
| `DEC-009` | API contracts, error envelope & keyset pagination conventions | `PROPOSED` | Drafted `/api/v1` envelope (`code`, `message`, `details`, `request_id`), `PATCH /datasets/{id}`, `GET /download`, cursor/keyset `/preview` | Adopt documented REST contracts and cursor/keyset preview pagination (`25–200` rows/page) | Ensures consistent frontend/backend types and `< 500 ms` deep-page previews | No *(implementation standard)* | `Phase 1` / `Phase 6` |
| `DEC-010` | Email provider & delivery configuration | `PENDING` | Required for production recovery links & security notifications; native Windows local dev uses console/dev mail logger (skipping Docker Mailpit) | Select transactional email / custom SMTP provider (e.g., Resend, Postmark, or AWS SES) for Supabase Auth & notifications | Ensures reliable delivery without spam/deliverability issues in staging/prod | Yes | `Phase 7` *(staging/prod)* |
| `DEC-011` | Official product name & domain | `PENDING` | Working name `Analytics Platform` | Confirm final product name and domain before public launch | Needed for public site branding, metadata, and auth emails | Yes | `Phase 7` |
| `DEC-012` | Testing tooling & observability alert thresholds | `PROPOSED` | Vitest + Playwright + pytest/Ruff/mypy; P95 `< 1.5s`, 5xx `> 1%` alerts | Adopt proposed test pyramid (`TESTING_STRATEGY.md`) and structured JSON logging (`MONITORING_AND_LOGGING.md`) | Gives measurable Phase 7 release-readiness verification | No *(follows doc specs)* | `Phase 1` / `Phase 7` |
| `DEC-013` | Background job queue selection (`ADR-005`) | `DEFERRED` (`PROPOSED` deferral) | Do not add Redis/Celery during scaffolding; use `IngestionJobDispatcher` interface + PostgreSQL `analysis_jobs` | Evaluate **Celery** vs. **ARQ** (or PostgreSQL `SKIP LOCKED` / subprocess workers), accounting for native Windows compatibility when durable async jobs are needed | Avoids premature Redis/broker overhead in Phase 1 while keeping worker seam clean | Yes *(when async queue added)* | `Phase 5` *(dispatcher)* / `Phase 8` *(durable queue)* |
| `DEC-014` | `ADR-004` Isolated DuckDB execution, limits & `EXPLAIN` deferral | `PROPOSED` *(Phase 9 `BLOCKED` on native Windows)* | Isolated worker/subprocess `:memory:` DuckDB over Parquet, `sqlglot` AST, OS/container sandbox, `30s` / `512 MB` / `10k` rows, `EXPLAIN` `DEFERRED` | Approve `ADR-004` isolated execution model, **stronger OS/container isolation mechanism** (native Windows AppContainer/Restricted Token + firewall vs. Linux container worker), provisional limits, and keeping `EXPLAIN` deferred | Prevents API blocking, memory exhaustion, and path leakage; bare Windows venv subprocesses lack full OS/container isolation | Yes | `Phase 9` |
| `DEC-015` | SQL Lab code editor library (`ADR-007`) | `DEFERRED` (`PROPOSED` candidate) | **CodeMirror 6** recommended candidate vs. Monaco | Confirm CodeMirror 6 (`@uiw/react-codemirror` + SQL dialect) at start of SQL Lab | Lightweight bundle and clean `JetBrains Mono` / Tailwind fit | Yes | `Phase 9` |
| `DEC-016` | Cloud compute hosting, region & S3-compatible storage vendor | `PENDING` | Native Windows + local disk (`./storage`) in dev (Docker Desktop & WSL2 skipped locally); cloud providers `PENDING` | Select cloud compute/worker host, primary region, and private S3-compatible storage (AWS S3 or Cloudflare R2) | Required before staging/production cloud deployment | Yes | `Phase 7` *(staging)* / `Phase 17` *(prod)* |
| `DEC-017` | Post-30-day account deletion purge & retry handling | `PENDING` / `PROPOSED` | 30-day `pending_deletion` approved; cross-store purge mechanics `PENDING` | Implement idempotent scheduled purge job (`Storage` → `public.*` → `auth.users`) with retry/dead-letter queue + completion email | Guarantees zero orphan blobs or partial deletions across Supabase & storage | Yes | `Phase 7` / `Phase 17` |
| `DEC-018` | Backup retention, PITR & deletion-from-backups aging + audit retention | `PENDING` / `PROPOSED` | Staging restore drill `CONFIRMED`; retention durations `PENDING` | Define Supabase PostgreSQL PITR/backup window, document backup-aging privacy disclosure, and set `audit_events` retention (`180–365 days`) | Required for production compliance and verified disaster recovery | Yes | `Phase 17` |
| `DEC-019` | Legacy `.xls`, email verification on sign-up, advanced cleaning & manual support recovery | `DEFERRED` | Preserved in roadmap, excluded from initial V1/V2 build | Keep deferred until core V1–V4 milestones or email/support ops are in place | Protects V1–V4 delivery focus without dropping long-term scope | No *(already deferred)* | Post-`V1`/`V2` |
| `DEC-020` | AI LLM provider, privacy terms, Python sandbox & token budgets (`V5`) | `DEFERRED` / `PENDING` *(Phase 14 `BLOCKED` on native Windows)* | Provider-agnostic `AIProviderAdapter` + isolated no-network container/microVM sandbox (`AI_ANALYST_ARCHITECTURE.md`) | Select zero-retention LLM provider, **isolated no-network container/microVM Python sandbox runtime**, and per-user rate/token caps before Phase 14 | Prevents premature V5 lock-in and protects data privacy/cost; native Windows venv cannot provide container/microVM isolation alone | Yes | `Phase 14` |

---

## 3. Readiness Gate & Phased Decision Schedule

**Key Principle:** We can begin **initial project scaffolding** (Next.js `src/` skeleton + FastAPI modular monolith skeleton) **before** finalizing decisions that belong to later features or releases.

| Milestone | Decisions Required Before Starting | Can Wait Until Later |
|---|---|---|
| **Initial Scaffolding (Phase 0)** | Approval of foundational stack (`Next.js`, `TypeScript`, `Tailwind`, `src/`, `FastAPI`, `Supabase Auth`, `Supabase PostgreSQL`) and `ADR-001`, `ADR-002.1`, `ADR-006` | Session TTL/revocation details, Parquet/ingestion limits, DuckDB isolation, background queue, SQL editor, cloud compute/S3 vendor |
| **Authentication (Version 1)** | Approved `ADR-002.1` Phase 2 specs (`DEC-002`–`DEC-005`: 1h token / 10s reuse, Option 3B app-managed revocation, ES256 JWKS, Strict PostgREST RLS Deny-All, backend-managed provisioning, Email + Google/GitHub OAuth) | Email/SMTP vendor (for local dev), SQL Lab, background queue |
| **Dataset Ingestion (Version 1)** | Finalize storage abstraction, Parquet snapshot design (`ADR-003`), and upload limits | SQL editor, DuckDB SQL Lab isolation, legacy `.xls` (`DEFERRED`), cloud S3 vendor (uses local storage first) |
| **Async Heavy Jobs (V1 Profiling / V2 Cleaning)** | Evaluate & select background queue (`Celery` vs. `ARQ`, `ADR-005`) | SQL editor, V5–V7 intelligence modules |
| **SQL Lab (Version 2)** | Finalize DuckDB isolation safeguards & test provisional limits (`ADR-004`), and select SQL editor (`ADR-007`, e.g., CodeMirror 6) | V3+ analytics, V5–V7 modules |

---

## Related Documents

- [Documentation Index](../README.md)
- [Architecture Decisions](../03-architecture/ARCHITECTURE_DECISIONS.md)
- [System Architecture](../03-architecture/SYSTEM_ARCHITECTURE.md)
- [Release Plan](../01-product/RELEASE_PLAN.md)
- [Development Roadmap](./DEVELOPMENT_ROADMAP.md)
- [Implementation Phases (Master Guide)](./IMPLEMENTATION_PHASES.md)
- [Implementation Progress Tracker](./IMPLEMENTATION_PROGRESS.md)
