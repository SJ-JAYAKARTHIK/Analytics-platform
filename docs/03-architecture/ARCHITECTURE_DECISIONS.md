# Architecture Decision Records (ADRs)

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** Living Decision Log (`CONFIRMED`, `PROPOSED`, `PENDING`, `DEFERRED`)  

---

## Simple Explanation

An **Architecture Decision Record (ADR)** writes down *why* we chose a specific technology or design pattern—what other options we compared, what trade-offs exist, and whether the choice is already approved or still awaiting confirmation. This keeps future developers from accidentally undoing smart choices or forgetting why a rule exists.

---

## Summary Register

| ADR | Title | Choice | Status |
|---|---|---|---|
| `ADR-001` | Modular Monolith vs. Microservices | Modular Monolith (separate backend domain modules; no microservices) | `CONFIRMED` |
| `ADR-002` *(updated via `ADR-002.1`)* | Authentication & Database Provider Architecture | Supabase Auth + Supabase PostgreSQL + Next.js SSR Gateway + FastAPI Token Verification | `CONFIRMED` *(Implementation details `PENDING`/`PROPOSED`)* |
| `ADR-003` | Analytical Storage Format | Immutable Original + Atomic Derived Parquet Snapshots | `PROPOSED` *(Recommended for approval)* |
| `ADR-004` | DuckDB Execution & Concurrency Model | Isolated Ephemeral Worker/Subprocess Contexts + OS & SQL Safeguards | `PROPOSED` |
| `ADR-005` | Background Job Queue | Defer Queue Tech Selection (`Celery` vs. `ARQ`) until async jobs are needed | `PROPOSED` *(Final selection deferred)* |
| `ADR-006` | Single-Owner Personal Workspace Model | Personal `workspace_id` per User + strict server-side ownership checks | `CONFIRMED` |
| `ADR-007` | SQL Lab Code Editor Library | CodeMirror 6 recommended candidate (selection deferred until SQL Lab) | `PROPOSED` *(Final selection deferred)* |

---

## ADR-001: Modular Monolith vs. Microservices
- **Status:** `CONFIRMED`
- **Problem:** We have 12+ functional modules across Versions 1–7, yet early development needs clarity, speed, testability, and low operational overhead.
- **Options Considered:**
  1. Separate microservices per module (Auth service, Cleaning service, SQL service, Visualization service).
  2. Modular monolith with FastAPI domain modules and separate worker processes when heavy async jobs are needed.
- **Confirmed Choice:** **Modular Monolith** with separate backend domain modules. **Do not introduce microservices.**
- **Advantages:** Single codebase to build, test, and deploy; zero network serialization overhead between domain services; simple local Docker setup; clear module boundaries preserve future extraction paths if ever needed.
- **Disadvantages:** Requires engineering discipline to avoid cross-domain coupling; API and Python data engines share a base runtime unless separated into API and worker containers.
- **Consequences:** All backend domains live under `backend/app/domains/` with strict router/service/repository boundaries.

---

## ADR-002 / ADR-002.1: Authentication & Database Architecture (Supabase Auth + Supabase PostgreSQL)
- **Status:** `CONFIRMED` *(Formally approved via `ADR-002.1`; specific operational parameters listed below remain `PENDING` / `PROPOSED`)*
- **Problem:** Choose the authentication provider, PostgreSQL database hosting/integration model, browser-to-backend session transport, and security policies for Version 1 and long-term platform scale.
- **Options Considered:**
  1. Self-managed FastAPI authentication using Argon2id password hashing + custom PostgreSQL session/reset tables (`ADR-002` initial `PROPOSED` draft).
  2. JWT stored in browser `localStorage`.
  3. **Supabase Auth + Supabase PostgreSQL** with Next.js SSR cookie integration/gateway and FastAPI access-token verification (`ADR-002.1`).
- **Confirmed Choice (`ADR-002.1`):**
  - **Authentication Provider:** **Supabase Auth** manages user authentication, password hashing, session issuance, and recovery workflows.
  - **Database:** **Supabase PostgreSQL** stores both authentication-related data (`auth.*` managed by Supabase) and application metadata (`public.*`).
  - **Frontend Session & Gateway:** **Next.js** uses **Supabase SSR** integration, secure cookies, and session refresh, and acts as the **gateway to FastAPI** (never storing tokens in browser `localStorage`).
  - **Backend Verification & Authorization:** **FastAPI** verifies Supabase access tokens and enforces application-level authorization (`ADR-006` personal workspace ownership).
  - **Analytics Separation:** **Analytics processing remains separate** (isolated DuckDB/Pandas/NumPy worker contexts per `ADR-004`).
- **Confirmed Security Policies (`CONFIRMED`):**
  - **Password Policy:** Minimum password length of **12 characters**; support passwords of **at least 128 characters** (without silent truncation); **Supabase manages password hashing**.
  - **Password Change:** Require **current-password verification**; **revoke all other active sessions** after password changes while **safely preserving the current session**.
  - **Active Sessions Management:** Provide **Active Sessions** management under **User Settings**, allowing **individual session revocation** and **sign-out of all other devices**.
  - **Account Deletion Recovery:** Account deletion includes a **30-day recovery period** before permanent purge.
  - **Lost-Email Recovery:** Support **normal email recovery**, **trusted authenticated-device recovery**, and **future manual support-assisted recovery** (`DEFERRED` operational workflow).
  - **Security Notifications:** Provide appropriate security notifications for security-sensitive account events.
- **Confirmed Long-Term Strategy (`CONFIRMED`):**
  - Keep **Supabase Auth** and **Supabase PostgreSQL** as the preferred long-term providers.
  - Scale compute, storage, and database capacity as necessary, optimize database performance, and scale analytics workers independently.
- **Required Security Controls & Guardrails (`CONFIRMED` Principles / `PROPOSED` Controls):**
  - **CSRF & Gateway Protections:** Rely on Next.js SSR secure cookie attributes (`HttpOnly`, `Secure`, `SameSite=Lax`), Origin/Referer checks on mutations, and exact-origin CORS where applicable.
  - **Rate Limiting & Anti-Enumeration:** Rate-limit authentication and recovery flows; return neutral non-enumerating responses on forgot-password/recovery requests.
  - **XSS Prevention:** Strict React output escaping, no `dangerouslySetInnerHTML` on untrusted data, and Content Security Policy (CSP) headers.
- **Outstanding Specifications (`PENDING` / `PROPOSED` — Not Yet Confirmed):**
  - Exact session expiry and refresh settings (`PENDING` / `PROPOSED`).
  - Immediate session-revocation enforcement strategy (`PENDING` / `PROPOSED`).
  - Backup retention and deletion handling (`PENDING` / `PROPOSED`).
  - Account deletion cleanup and retry strategy (`PENDING` / `PROPOSED`).
  - Email provider and delivery configuration (`PENDING`).
  - Supabase RLS policies and FastAPI authorization details (`PENDING` / `PROPOSED`).
  - JWT signing-key verification and rotation procedure (`PENDING` / `PROPOSED`).
- **Advantages:** Eliminates custom password-hashing/reset-token maintenance; keeps credentials and auth tables inside managed Supabase PostgreSQL; gives Next.js clean SSR cookie/refresh handling while FastAPI remains stateless/token-verified and analytics workers stay decoupled.
- **Disadvantages:** Introduces dependency on Supabase Auth token/session semantics (requiring explicit immediate-revocation enforcement design and JWT key rotation handling) and custom email/SMTP configuration for production notifications.
- **Consequences:** All authentication, authorization, database, API, UI, and testing docs align with `ADR-002.1` while keeping all seven outstanding specifications clearly marked `PENDING` / `PROPOSED`.

---

## ADR-003: Data Ingestion, Storage & Derived Parquet Snapshots
- **Status:** `CONFIRMED` (CSV/XLSX/JSON formats, Original File Preservation, Canonical Statuses, Private Storage) / `PROPOSED` (Parquet Snapshots, Validation Limits, Worker Processing, Formula Protection & Retention Mechanics) — *Recommended for owner approval before Phase 5*
- **Problem:** Repeatedly parsing raw CSV, Excel (`.xlsx`), and nested JSON files on every paginated preview, SQL query, cleaning preview, and EDA calculation is expensive and can introduce type inconsistencies, while object storage and Supabase PostgreSQL do not share a single ACID transaction.
- **Options Considered:**
  1. Re-read raw `.csv` / `.xlsx` / `.json` files on every request.
  2. Load every user dataset as dynamic tables inside Supabase PostgreSQL.
  3. Preserve the original uploaded file unchanged, store dataset/version metadata in **Supabase PostgreSQL**, and create derived **Parquet** snapshots in private object storage.
- **Recommended & Consolidated Design:**
  - **Supported Formats & Spreadsheet Rules (`CONFIRMED` formats / `PROPOSED` parsing):** Upload **CSV**, **XLSX**, and **JSON** (`.xls` `DEFERRED`). Stream CSV (`pyarrow.csv`/chunked `pandas`) with UTF-8 preference and fallback warning; stream XLSX (`openpyxl` `read_only=True`, `data_only=True`) with sheet selection persisted in `dataset_versions.ingestion_metadata` and encrypted workbook rejection; stream JSON arrays/NDJSON with depth caps (`10` levels `PROPOSED`).
  - **File Validation, Security & Limits (`PROPOSED`):** Ignore browser `Content-Type` headers; validate content structure, ZIP-bomb decompression ratios/entry counts (`.xlsx`), and disable XML external entities (XXE). Enforce provisional Version 1 bounds of **`50 MB`**, **`1,000,000` rows**, and **`500` columns** incrementally during streaming.
  - **Original-File Preservation (`CONFIRMED`):** Never overwrite or mutate original uploaded files; track SHA-256 checksums without merging duplicate uploads.
  - **Object Storage Strategy (`CONFIRMED` direction / `PROPOSED` adapter):** Store all files under non-guessable UUID keys (`workspaces/{workspace_id}/...`) behind a unified `StorageAdapter` (local filesystem in dev → private S3-compatible storage in cloud; S3 vendor `PENDING`). Never expose static `/storage/...` URLs; serve authenticated downloads only after server-side ownership checks.
  - **Metadata, Versions & Canonical Statuses (`CONFIRMED` statuses / `PROPOSED` metadata JSONB):** Store dataset identity in `datasets`/`stored_files` and version lineage (`original_file_id`, `analytical_file_id`, `parent_version_id`, `ingestion_metadata`) in **Supabase PostgreSQL**. Enforce canonical `datasets.status` (`uploaded`, `queued`, `processing`, `ready`, `failed`) and `analysis_jobs.status` (`queued`, `running`, `succeeded`, `failed`, `cancelled`).
  - **Worker Flow, Atomic Publication, Failures & Retries (`PROPOSED`):** Use a queue-agnostic `IngestionJobDispatcher` (`ADR-005` defers Celery vs. ARQ). Workers write Parquet (`pyarrow`, ZSTD) to staging, verify schema/row counts, and atomically publish before marking `datasets.status = 'ready'`. On failure, clean temporary/orphan files and run periodic orphan reconciliation.
  - **Preview, Pagination & Export Formula Protection (`PROPOSED`):** Serve `/preview` via bounded Parquet row-group slicing / keyset pagination (`<= 200` rows/page, truncating ultra-long preview text cells `> 500` chars). On CSV/Excel exports, neutralize dangerous leading formula triggers (`=`, `+`, `-`, `@`, `\t`, `\r`, including after leading whitespace) on text cells without altering numeric negatives or the untouched original upload.
  - **Storage Cleanup & Account Deletion Integration (`CONFIRMED` 30-day window / `PENDING` purge & retry):** Dataset/project deletions cascade metadata and queue async blob removal; account deletion triggers a 30-day `pending_deletion` recovery period followed by cross-store purge across Object Storage, Supabase PostgreSQL, and Supabase Auth.
- **Decisions Requiring Owner Approval Before Phase 5:**
  1. Approve derived Parquet snapshot representation (`pyarrow`) and `StorageAdapter` abstraction.
  2. Approve provisional Version 1 upload bounds (`50 MB`, `1,000,000` rows, `500` columns).
  3. Approve S3-compatible object storage vendor (needed before Staging/Cloud deployment; local dev uses filesystem).
  4. Approve post-30-day cross-store purge/retry policy before production launch.
- **Advantages:** Clean separation between Supabase PostgreSQL metadata and analytical files; reproducible version snapshots; seamless local-to-S3 migration behind one storage interface.
- **Disadvantages:** Modest additional storage usage per version and a conversion step during upload/cleaning.
- **Consequences:** Must be finalized before Phase 5 (Dataset Storage and Upload); requires `pyarrow` and `openpyxl` in backend processing dependencies.

---

## ADR-004: Isolated DuckDB Execution & Concurrency Model
- **Status:** `PROPOSED` *(Must be finalized before Phase 9 — SQL Lab implementation)*
- **Problem:** DuckDB is an embedded, in-process analytical engine. Running concurrent user SQL queries inside FastAPI's async HTTP workers risks blocking web requests, hitting single-writer file locks, leaking local files, or crashing the API server on memory-heavy queries.
- **Options Considered:**
  1. Shared persistent `.duckdb` file accessed directly by FastAPI web workers.
  2. Ephemeral per-query in-memory DuckDB connections executed inside **isolated worker processes or bounded subprocesses** reading authorized Parquet-backed dataset files.
  3. Deploying a separate multi-tenant SQL analytics cluster in Version 2.
- **Recommended & Consolidated Design (Preserves Modular Monolith — No Unrestricted DuckDB in FastAPI):**
  - **Isolated Execution Context:** Execute every user SQL query inside an **ephemeral `:memory:` DuckDB instance in an isolated worker process or bounded subprocess**—**never** place unrestricted DuckDB execution inside the FastAPI request process.
  - **Authorized Parquet-Backed Dataset Access Only (`CONFIRMED` rule / `PROPOSED` view binding):** Resolve dataset ownership server-side from `current_workspace.id` and active project (`ADR-006`). Bind read-only views strictly to authorized backend-resolved Parquet snapshot paths (never accepting user-supplied paths or `s3://`/URL strings).
  - **SQL Parsing, AST Validation & Permitted Statements (`PROPOSED`):** Parse every query with `sqlglot` (DuckDB dialect) before execution. Allow only single read-only **`SELECT`** or **`WITH ... SELECT`** statements. Keep **`EXPLAIN` `DEFERRED` by default** unless a validated, sanitized plan wrapper guarantees zero leakage of internal filesystem paths or infrastructure layout ([SQL Engine Design](../04-database-and-data/SQL_ENGINE_DESIGN.md)). Reject DDL, DML, multi-statement batches, and unauthorized schema/catalog qualifiers.
  - **Function Allowlists & Dangerous-Operation Restrictions (`PROPOSED`):** Maintain an explicit allowlist of safe scalar, date/string, math, window, and aggregate functions. Explicitly block external readers (`read_csv`, `read_parquet`, `read_json`, `glob`, `httpfs`), `COPY`, `ATTACH`, `DETACH`, `INSTALL`, `LOAD`, `PRAGMA`, `SET`, `RESET`, `CREATE SECRET`, and system/filesystem introspection functions. Lock DuckDB via `SET enable_external_access = false;` and `SET lock_configuration = true;` after binding authorized views.
  - **OS/Container Isolation, Timeouts, Memory, Resource & Result-Size Limits (`PROPOSED`):** Because **SQL validation and DuckDB settings alone do not guarantee complete isolation**, enforce OS/container-level isolation (restricted filesystem read-only access to authorized dataset files + `0700` scratch directory, no unrestricted outbound network, no secrets in query environment). Apply provisional limits (to be validated by testing): **`30-second` wall-clock timeout**, **`512 MB` DuckDB `memory_limit`**, **`2` threads**, bounded concurrent queries (global + per-user), **`10,000`-row** bounded cursor fetch (`fetchmany` / Arrow batch cap, preserving query semantics rather than blindly wrapping in `LIMIT`), and max response byte cap.
  - **Cancellation, Error Handling, Query History & Auditability (`PROPOSED`):** Support user-initiated cancellation and process-group kill on timeout with guaranteed scratch-directory cleanup. Record runs in `query_runs` (`queued`, `running`, `succeeded`, `failed`, `timeout`, `cancelled`) and audit telemetry without emitting raw SQL text or result rows into general server logs. Translate DuckDB errors into safe plain-English messages without exposing paths or stack traces.
- **Unresolved Decisions & Dependencies Requiring Approval Before Phase 9:**
  1. Approve isolated subprocess/worker execution model and OS/container sandboxing mechanism.
  2. Validate and confirm provisional limits (`30s` timeout, `512 MB` RAM, `10,000` rows, global/per-user concurrency caps).
  3. Confirm `EXPLAIN` remains `DEFERRED` vs. specifying a sanitized plan format.
  4. Resolve `ADR-005` background job queue if long-running async SQL jobs share the worker pool.
- **Advantages:** Avoids `.duckdb` file locking; isolates memory spikes and crashes from the API process; enables clean timeout termination.
- **Disadvantages:** Small per-query process/worker dispatch overhead; cross-request temporary tables do not persist (use CTEs or saved queries).
- **Consequences:** All SQL Lab, Visualization, and Dashboard queries route through a central SQL validator and isolated execution service ([SQL Engine Design](../04-database-and-data/SQL_ENGINE_DESIGN.md)).

---

## ADR-005: Background Job Queue Selection
- **Status:** `PROPOSED` *(Final technology selection deferred until background jobs are required)*
- **Problem:** Dataset parsing/profiling, large cleaning jobs, heavy EDA, and PDF/Excel report generation must not block HTTP web requests.
- **Options Considered:**
  1. Introduce Redis + Celery immediately during Phase 0 scaffolding.
  2. Defer queue infrastructure during initial scaffolding, then evaluate **Celery** vs. **ARQ** (with Redis) when durable background jobs are required for ingestion, profiling, cleaning, and reporting.
- **Recommended Choice:** **Do not introduce Redis or a background queue during initial scaffolding.** Introduce durable background processing when ingestion, profiling, cleaning, and reporting require it, and evaluate **Celery** vs. **ARQ** at that milestone without prematurely locking in a specific technology now.
- **Evaluation Criteria at That Milestone:**
  - **Reliability:** Persistence across worker/API restarts and dead-letter handling.
  - **Task execution requirements:** Compatibility with CPU-bound synchronous Python/Pandas/DuckDB workloads vs. asyncio tasks.
  - **Retries:** Configurable exponential backoff and idempotent retry support.
  - **Progress tracking:** Clean state/percentage updates into `analysis_jobs`.
  - **Operational complexity:** Memory footprint, local Docker setup, and monitoring tooling.
- **Advantages:** Keeps Phase 0 scaffolding lean and fast; bases the final queue choice on real Version 1/2 workload characteristics.
- **Disadvantages:** Requires adding Redis and a worker entrypoint when async ingestion/profiling is implemented.

---

## ADR-006: Single-Owner Personal Workspace Isolation (V1–V4)
- **Status:** `CONFIRMED`
- **Problem:** Strict project scope excludes team management, organization invitations, and complex RBAC interfaces, while data isolation between users must remain airtight.
- **Confirmed Choice:** Auto-create one personal `workspace` per user on registration, scope tenant-owned records with `workspace_id`, and **explicitly enforce server-side ownership verification** for every operation involving:
  - Projects
  - Datasets
  - Uploaded files
  - SQL queries
  - Dashboards
  - Reports
  - All other user-owned resources
- **Mandatory Security Rule:** **Never trust a `workspace_id` received from the browser** without verifying ownership against the authenticated user on the server. **Do not introduce team management, invitations, or complex RBAC.**
- **Consequences:** Simple, unambiguous ownership checks (`workspace.owner_user_id == current_user.id`) across all backend repositories and services.

---

## ADR-007: SQL Editor Component (CodeMirror 6 vs. Monaco)
- **Status:** `PROPOSED` *(Final selection deferred until SQL Lab implementation)*
- **Problem:** Version 2 SQL Lab needs syntax highlighting, line numbers, keyboard shortcuts, and schema autocomplete without unnecessarily bloating the frontend bundle.
- **Options Considered:**
  1. **CodeMirror 6** (`@uiw/react-codemirror` + SQL dialect extensions).
  2. **Monaco Editor** (`@monaco-editor/react`).
- **Recommended Choice:** Retain **CodeMirror 6** as the current recommended candidate, deferring final selection (and package installation) until **Version 2 SQL Lab implementation**. Do not install dependencies or generate application code prematurely.
- **Advantages:** Lightweight bundle footprint, clean Tailwind/`JetBrains Mono` integration, and better tablet responsiveness compared to Monaco.
- **Disadvantages:** Fewer IDE-only features than Monaco (not required for SQL Lab).

---

## Related Documents

- [System Architecture](./SYSTEM_ARCHITECTURE.md)
- [SQL Engine Design](../04-database-and-data/SQL_ENGINE_DESIGN.md)
- [Authentication Design](../05-security/AUTHENTICATION_DESIGN.md)
- [Authorization Design](../05-security/AUTHORIZATION_DESIGN.md)
- [Project Context](../09-quality-and-planning/PROJECT_CONTEXT.md)
