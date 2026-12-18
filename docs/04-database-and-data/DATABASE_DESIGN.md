# Database Design

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Supabase PostgreSQL Metadata & Auth Store — `ADR-002.1`, `DEC-003` Option 3B, `DEC-005` Strict PostgREST RLS Deny-All, Core Entities) / `PROPOSED` & `PENDING` (Future V2–V7 Tables & Purge/Backup Mechanics)  
**Consolidated From:** Root `docs/DATABASE_DESIGN.md` (expanded with all approved scope tables, exact PostgreSQL types, constraints, indexes, and updated for `ADR-002.1` Supabase Auth + Supabase PostgreSQL; `workspace_memberships` removed per Strict Scope Restrictions)

---

## Simple Explanation

**Supabase PostgreSQL** is our platform's permanent record book. It stores both **authentication-related records** (managed by Supabase Auth in its `auth.*` schema) and **application metadata** (in `public.*` tables). It does **not** store raw 100,000-row CSV files inside regular database tables (that would slow down the database). Instead, PostgreSQL stores structured metadata—user profiles, personal workspaces, which projects exist, where uploaded files live in Object Storage, what columns a dataset has, saved SQL queries, chart settings, dashboard layouts, and security logs.

---

## 1. Design Principles (`CONFIRMED`)

- **Supabase Auth + Supabase PostgreSQL (`ADR-002.1`):** Supabase Auth manages authentication credentials, password hashing, sessions, and recovery tokens in Supabase's `auth.*` schema (`auth.users`, `auth.sessions`, etc.). Application tables in `public.*` reference the Supabase Auth user UUID (`auth.users.id`).
- **Metadata vs. Analytical Data Separation:** Supabase PostgreSQL stores structured auth and application metadata; raw files and analytical Parquet files live in Object Storage (`stored_files`).
- **Workspace & User Scoping (`ADR-006`):** Every tenant-owned table includes `workspace_id` (representing the user's personal workspace in Versions 1–4).
- **UUID Primary Keys:** Use `UUID` (`gen_random_uuid()`) primary keys on all core tables; never rely on UUID secrecy as authorization.
- **Supabase RLS & FastAPI Authorization (`CONFIRMED` — `DEC-005`):** Enable Row Level Security (`RLS`) on all `public.*` application tables with **Strict PostgREST Deny-All** (no permissive `anon` or `authenticated` PostgREST policies). FastAPI connects via backend `DATABASE_URL` and enforces `workspace_id` ownership server-side (`ADR-006`).
- **Immutability & Lineage:** `dataset_versions` track derived datasets (`v2`, `v3`) while preserving original uploads (`v1`).
- **Strict Scope Compliance:** No tables for billing, subscriptions, organization invitations, or multi-user team roles are included in Versions 1–4.
- **Canonical Status Alignment (`CONFIRMED`):** `datasets.status` uses (`uploaded`, `queued`, `processing`, `ready`, `failed`) and `analysis_jobs.status` uses (`queued`, `running`, `succeeded`, `failed`, `cancelled`). Artifact readiness tables (`eda_results`, `reports`) use `ready` when their generated output is available for display/download.

---

## 2. Entity Relationship Diagram

```mermaid
erDiagram
    AUTH_USERS ||--|| USERS : "maps 1:1 (auth.users.id)"
    USERS ||--|| USER_PREFERENCES : configures
    USERS ||--|| WORKSPACES : owns
    WORKSPACES ||--o{ PROJECTS : contains
    WORKSPACES ||--o{ STORED_FILES : owns
    WORKSPACES ||--o{ AUDIT_EVENTS : logs
    PROJECTS ||--o{ DATASETS : contains
    PROJECTS ||--o{ SAVED_QUERIES : contains
    PROJECTS ||--o{ QUERY_RUNS : records
    PROJECTS ||--o{ VISUALIZATIONS : contains
    PROJECTS ||--o{ DASHBOARDS : contains
    PROJECTS ||--o{ REPORTS : contains
    PROJECTS ||--o{ ANALYSIS_JOBS : runs
    DATASETS ||--o{ DATASET_VERSIONS : tracks
    STORED_FILES ||--o{ DATASET_VERSIONS : backs
    DATASET_VERSIONS ||--o{ DATASET_COLUMNS : describes
    DATASET_VERSIONS ||--o{ CLEANING_OPERATIONS : produces
    DATASET_VERSIONS ||--o{ EDA_RESULTS : summarizes
    DATASET_VERSIONS ||--o{ VISUALIZATIONS : feeds
    SAVED_QUERIES ||--o{ QUERY_RUNS : executes
    SAVED_QUERIES ||--o{ VISUALIZATIONS : feeds
    DASHBOARDS ||--o{ DASHBOARD_COMPONENTS : arranges
    VISUALIZATIONS ||--o{ DASHBOARD_COMPONENTS : renders
    STORED_FILES ||--o{ REPORTS : exports
```

---

## 3. Core Tables Specification

### 3.1 `users` (`Version 1` — Application Profile Mirror Linked to `auth.users`)
- **Purpose:** Stores application-level user profile, account status, and deletion-recovery state linked 1:1 to Supabase Auth (`auth.users.id`). **Credentials and password hashes are managed exclusively by Supabase Auth (`CONFIRMED` — no `password_hash` column in application tables).**
- **Columns:**
  - `id` (`UUID`, `PK`, `FK -> auth.users.id ON DELETE CASCADE`)
  - `email` (`VARCHAR(255)`, `NOT NULL`, `UNIQUE` — normalized lowercase/trimmed mirror synced from Supabase Auth)
  - `display_name` (`VARCHAR(120)`, `NOT NULL`)
  - `status` (`VARCHAR(20)`, `NOT NULL`, default `'active'`, `CHECK (status IN ('active', 'disabled', 'pending_deletion'))`)
  - `deletion_requested_at` (`TIMESTAMPTZ`, `NULL` — start of `CONFIRMED` **30-day recovery period**)
  - `deletion_scheduled_for` (`TIMESTAMPTZ`, `NULL` — `deletion_requested_at + 30 days`)
  - `created_at` (`TIMESTAMPTZ`, `NOT NULL`, default `now()`)
  - `updated_at` (`TIMESTAMPTZ`, `NOT NULL`, default `now()`)
- **Indexes:** Unique index on `LOWER(email)`, `(status, deletion_scheduled_for)`.
- **Business Rules:** Never store passwords or hashes in `public.users`; Supabase Auth manages password hashing (`12+` char minimum, `>= 128` chars supported). Email verification fields remain `DEFERRED` until an email delivery provider is selected and configured.

### 3.2 Authentication Sessions (`auth.sessions` — Supabase Auth Managed)
- **Supabase `auth.sessions` (`CONFIRMED` Provider):** Supabase Auth manages active user sessions and refresh tokens inside Supabase's `auth.*` schema—replacing any custom self-managed `user_sessions` table.
- **Active Sessions Management (`CONFIRMED` Requirement):** User Settings exposes Active Sessions (individual session revocation and sign-out of all other devices) backed by Supabase Auth session management.
- **App-Managed Session Revocation (`CONFIRMED` — `DEC-003` Option 3B):** Because Supabase Free uses a 1-hour access-token TTL and client SDKs do not expose full single-session listing/revocation APIs, application tables in `public.*` (session tracking / revocation markers and `tokens_valid_after`) plus `public.users.status` are checked by FastAPI on authenticated requests for immediate enforcement of logout, password change, individual session revocation, sign-out-others, and account deletion. *(Out-of-band external revocations outside app control remain bounded by the 1-hour JWT TTL.)*

### 3.3 Password Recovery & Security Policies (`Supabase Auth Managed`)
- **Password Recovery Tokens (`CONFIRMED` Provider):** Supabase Auth manages password-reset/recovery tokens and password hashing internally—replacing any custom `password_reset_tokens` table.
- **Approved Policies (`CONFIRMED`):** Minimum 12-character passwords, support for >= 128 characters without silent truncation, current-password verification on password change, revoking other active sessions while preserving the current session, 30-day account deletion recovery period, lost-email recovery modes, and security notifications.
- **Approved Operational Specs (`CONFIRMED` — `DEC-002`–`DEC-005`):** `1-hour` access-token TTL / `10-second` refresh reuse interval (`DEC-002`), Option 3B app-managed session revocation (`DEC-003`), ES256 JWKS verification (`DEC-004`), Strict PostgREST RLS Deny-All (`DEC-005`), and **backend-managed provisioning** (no `auth.users` DB triggers). Email provider/delivery configuration (`DEC-010`) and post-30-day account deletion cleanup/retry/backup handling (`DEC-017`, `DEC-018`) remain `PENDING` / `PROPOSED`.

### 3.4 `user_preferences` (`Version 1`)
- **Purpose:** Stores basic personal UI/account settings per user.
- **Columns:**
  - `user_id` (`UUID`, `PK`, `FK -> users.id ON DELETE CASCADE`)
  - `theme` (`VARCHAR(16)`, `NOT NULL`, default `'light'`, `CHECK (theme IN ('light', 'dark', 'system'))`)
  - `default_page_size` (`INTEGER`, `NOT NULL`, default `50`, `CHECK (default_page_size BETWEEN 10 AND 200)`)
  - `date_format` (`VARCHAR(32)`, `NOT NULL`, default `'YYYY-MM-DD'`)
  - `updated_at` (`TIMESTAMPTZ`, `NOT NULL`)

### 3.5 `workspaces` (`Version 1`)
- **Purpose:** Personal isolation container automatically provisioned 1:1 per user in V1–V4.
- **Columns:**
  - `id` (`UUID`, `PK`)
  - `owner_user_id` (`UUID`, `NOT NULL`, `UNIQUE`, `FK -> users.id ON DELETE CASCADE`)
  - `name` (`VARCHAR(120)`, `NOT NULL`, default `'Personal Workspace'`)
  - `created_at` (`TIMESTAMPTZ`, `NOT NULL`)
  - `updated_at` (`TIMESTAMPTZ`, `NOT NULL`)
- **Business Rules:** Provisioned idempotently by **backend-managed provisioning** (`CONFIRMED` — no `auth.users` database triggers) inside one backend DB transaction alongside `public.users` and `public.user_preferences` on registration or first authenticated OAuth/SSR login; prevents schema churn if future sharing is ever approved later.

### 3.6 `projects` (`Version 1`)
- **Purpose:** Organizes datasets, queries, charts, dashboards, and reports.
- **Columns:**
  - `id` (`UUID`, `PK`)
  - `workspace_id` (`UUID`, `NOT NULL`, `FK -> workspaces.id ON DELETE CASCADE`)
  - `name` (`VARCHAR(160)`, `NOT NULL`)
  - `description` (`TEXT`, `NULL`)
  - `objective` (`TEXT`, `NULL`)
  - `status` (`VARCHAR(20)`, `NOT NULL`, default `'active'`, `CHECK (status IN ('active', 'archived'))`)
  - `created_by` (`UUID`, `NOT NULL`, `FK -> users.id`)
  - `created_at` (`TIMESTAMPTZ`, `NOT NULL`)
  - `updated_at` (`TIMESTAMPTZ`, `NOT NULL`)
- **Indexes:** `(workspace_id, status, updated_at DESC)`.

### 3.7 `stored_files` (`Version 1`)
- **Purpose:** Metadata and non-guessable object-storage key references for originals, Parquet copies, and exports.
- **Columns:**
  - `id` (`UUID`, `PK`)
  - `workspace_id` (`UUID`, `NOT NULL`, `FK -> workspaces.id ON DELETE CASCADE`)
  - `storage_key` (`VARCHAR(512)`, `NOT NULL`, `UNIQUE`)
  - `file_role` (`VARCHAR(32)`, `NOT NULL`, `CHECK (file_role IN ('original_upload', 'analytical_parquet', 'query_export', 'report_export'))`)
  - `original_filename` (`VARCHAR(255)`, `NOT NULL` — display only, sanitized)
  - `content_type` (`VARCHAR(128)`, `NOT NULL`)
  - `size_bytes` (`BIGINT`, `NOT NULL`, `CHECK (size_bytes >= 0)`)
  - `sha256_checksum` (`CHAR(64)`, `NOT NULL`)
  - `created_at` (`TIMESTAMPTZ`, `NOT NULL`)
- **Indexes:** `(workspace_id, file_role)`, `(storage_key)`.
- **Business Rules:** Storage keys use UUIDs (`workspaces/{ws_id}/files/{uuid}`), never user-supplied filenames.

### 3.8 `datasets` (`Version 1`)
- **Purpose:** Logical dataset entity inside a project, pointing to current active version and original file.
- **Columns:**
  - `id` (`UUID`, `PK`)
  - `workspace_id` (`UUID`, `NOT NULL`, `FK -> workspaces.id ON DELETE CASCADE`)
  - `project_id` (`UUID`, `NOT NULL`, `FK -> projects.id ON DELETE CASCADE`)
  - `name` (`VARCHAR(160)`, `NOT NULL`)
  - `source_format` (`VARCHAR(16)`, `NOT NULL`, `CHECK (source_format IN ('csv', 'xlsx', 'json'))`)
  - `original_file_id` (`UUID`, `NOT NULL`, `FK -> stored_files.id`)
  - `active_version_id` (`UUID`, `NULL` — set after `v1` is created; updated on clean/undo/redo)
  - `status` (`VARCHAR(20)`, `NOT NULL`, `CHECK (status IN ('uploaded', 'queued', 'processing', 'ready', 'failed'))`)
  - `last_opened_at` (`TIMESTAMPTZ`, `NULL`)
  - `created_by` (`UUID`, `NOT NULL`, `FK -> users.id`)
  - `created_at` (`TIMESTAMPTZ`, `NOT NULL`)
  - `updated_at` (`TIMESTAMPTZ`, `NOT NULL`)
- **Indexes:** `(workspace_id, project_id)`, `(workspace_id, last_opened_at DESC)`.

### 3.9 `dataset_versions` (`Version 1` + `Version 2` Cleaning)
- **Purpose:** Immutable snapshot metadata for `v1` (original) and derived versions (`v2`, `v3`, ...).
- **Columns:**
  - `id` (`UUID`, `PK`)
  - `workspace_id` (`UUID`, `NOT NULL`, `FK -> workspaces.id ON DELETE CASCADE`)
  - `dataset_id` (`UUID`, `NOT NULL`, `FK -> datasets.id ON DELETE CASCADE`)
  - `version_number` (`INTEGER`, `NOT NULL`, `CHECK (version_number >= 1)`)
  - `parent_version_id` (`UUID`, `NULL`, `FK -> dataset_versions.id`)
  - `analytical_file_id` (`UUID`, `NULL`, `FK -> stored_files.id` — Parquet snapshot)
  - `row_count` (`BIGINT`, `NULL`)
  - `column_count` (`INTEGER`, `NULL`)
  - `is_original` (`BOOLEAN`, `NOT NULL`, default `false`)
  - `is_undone` (`BOOLEAN`, `NOT NULL`, default `false` — supports redo branch tracking)
  - `ingestion_metadata` (`JSONB`, `NOT NULL`, default `'{}'::jsonb` — `PROPOSED` upload/parsing metadata for that version)
  - `created_by` (`UUID`, `NOT NULL`, `FK -> users.id`)
  - `created_at` (`TIMESTAMPTZ`, `NOT NULL`)
- **Constraints:** `UNIQUE (dataset_id, version_number)`.
- **Indexes:** `(dataset_id, version_number DESC)`, `(workspace_id)`.
- **Dataset vs. Dataset-Version Metadata Separation (`PROPOSED`):**
  - **Dataset level (`datasets` + `stored_files`):** Stores logical dataset identity (`name`, `project_id`, `workspace_id`), `source_format` (`csv`, `xlsx`, `json`), `original_file_id` (linking to `stored_files.original_filename`, `content_type`, `size_bytes`, `sha256_checksum`), `active_version_id`, and canonical `status`.
  - **Dataset-version level (`dataset_versions.ingestion_metadata`):** Stores version-specific parsing and processing metadata for `v1` (and processing provenance for derived versions) **without duplicating** `source_format`, `original_filename`, `size_bytes`, or `sha256_checksum`:
    - `selected_sheet` (for `.xlsx` workbooks)
    - `detected_encoding` and `encoding_fallback_warning` (e.g., UTF-8 vs. `latin-1` fallback)
    - `null_markers` (configured markers applied) and `null_marker_conversion_counts`
    - `parser_info` (e.g., parser used, detected CSV delimiter, JSON array vs. NDJSON shape)
    - `ingestion_warnings` (e.g., Excel formula cells lacking cached values)
    - `processing_metadata` (e.g., parse duration and schema verification status for that version)

### 3.10 `dataset_columns` (`Version 1`)
- **Purpose:** Structured column-level schema and quality metadata per dataset version.
- **Columns:**
  - `id` (`UUID`, `PK`)
  - `workspace_id` (`UUID`, `NOT NULL`, `FK -> workspaces.id ON DELETE CASCADE`)
  - `dataset_version_id` (`UUID`, `NOT NULL`, `FK -> dataset_versions.id ON DELETE CASCADE`)
  - `column_index` (`INTEGER`, `NOT NULL`)
  - `column_name` (`VARCHAR(255)`, `NOT NULL`)
  - `sql_identifier` (`VARCHAR(255)`, `NOT NULL` — safe normalized SQL name)
  - `inferred_type` (`VARCHAR(32)`, `NOT NULL`, `CHECK (inferred_type IN ('integer', 'float', 'string', 'boolean', 'date', 'datetime'))`)
  - `null_count` (`BIGINT`, `NOT NULL`, default `0`)
  - `distinct_count` (`BIGINT`, `NULL`)
  - `sample_values` (`JSONB`, `NOT NULL`, default `'[]'::jsonb`)
- **Constraints:** `UNIQUE (dataset_version_id, column_index)`, `UNIQUE (dataset_version_id, column_name)`.
- **Indexes:** `(dataset_version_id, column_index)`.

### 3.11 `cleaning_operations` (`Version 2`)
- **Purpose:** Auditable transformation log linking a source version to a resulting cleaned version.
- **Columns:**
  - `id` (`UUID`, `PK`)
  - `workspace_id` (`UUID`, `NOT NULL`, `FK -> workspaces.id ON DELETE CASCADE`)
  - `dataset_id` (`UUID`, `NOT NULL`, `FK -> datasets.id ON DELETE CASCADE`)
  - `source_version_id` (`UUID`, `NOT NULL`, `FK -> dataset_versions.id`)
  - `target_version_id` (`UUID`, `NOT NULL`, `FK -> dataset_versions.id`)
  - `step_order` (`INTEGER`, `NOT NULL`)
  - `operation_type` (`VARCHAR(64)`, `NOT NULL` — Version 2 essential operations (`PROPOSED` identifiers): `handle_missing`, `remove_duplicates`, `cast_type`, `rename_column`, `remove_columns`, `filter_rows`, `clean_text`; extensible for future advanced cleaning)
  - `parameters` (`JSONB`, `NOT NULL`)
  - `impact_summary` (`JSONB`, `NOT NULL` — rows modified/removed, columns changed)
  - `created_by` (`UUID`, `NOT NULL`, `FK -> users.id`)
  - `created_at` (`TIMESTAMPTZ`, `NOT NULL`)
- **Indexes:** `(dataset_id, created_at DESC)`, `(target_version_id)`.

### 3.12 `saved_queries` (`Version 2`)
- **Purpose:** Stores user-named SQL scripts inside a project.
- **Columns:**
  - `id` (`UUID`, `PK`)
  - `workspace_id` (`UUID`, `NOT NULL`, `FK -> workspaces.id ON DELETE CASCADE`)
  - `project_id` (`UUID`, `NOT NULL`, `FK -> projects.id ON DELETE CASCADE`)
  - `name` (`VARCHAR(160)`, `NOT NULL`)
  - `description` (`TEXT`, `NULL`)
  - `sql_text` (`TEXT`, `NOT NULL`)
  - `created_by` (`UUID`, `NOT NULL`, `FK -> users.id`)
  - `created_at` (`TIMESTAMPTZ`, `NOT NULL`)
  - `updated_at` (`TIMESTAMPTZ`, `NOT NULL`)
- **Indexes:** `(workspace_id, project_id, updated_at DESC)`.

### 3.13 `query_runs` (`Version 2`)
- **Purpose:** Records SQL Lab execution history, timing, row counts, and safe error summaries.
- **Columns:**
  - `id` (`UUID`, `PK`)
  - `workspace_id` (`UUID`, `NOT NULL`, `FK -> workspaces.id ON DELETE CASCADE`)
  - `project_id` (`UUID`, `NOT NULL`, `FK -> projects.id ON DELETE CASCADE`)
  - `saved_query_id` (`UUID`, `NULL`, `FK -> saved_queries.id ON DELETE SET NULL`)
  - `sql_text` (`TEXT`, `NOT NULL`)
  - `status` (`VARCHAR(20)`, `NOT NULL`, `CHECK (status IN ('queued', 'running', 'succeeded', 'failed', 'timeout', 'cancelled'))`)
  - `duration_ms` (`INTEGER`, `NULL`)
  - `row_count` (`BIGINT`, `NULL`)
  - `result_file_id` (`UUID`, `NULL`, `FK -> stored_files.id` — bounded cached result)
  - `error_message` (`TEXT`, `NULL`)
  - `executed_by` (`UUID`, `NOT NULL`, `FK -> users.id`)
  - `created_at` (`TIMESTAMPTZ`, `NOT NULL`)
- **Indexes:** `(workspace_id, project_id, created_at DESC)`.

### 3.14 `eda_results` (`Version 3`)
- **Purpose:** Stores computed statistical summaries, correlation matrices, outlier counts, and automated findings per dataset version.
- **Columns:**
  - `id` (`UUID`, `PK`)
  - `workspace_id` (`UUID`, `NOT NULL`, `FK -> workspaces.id ON DELETE CASCADE`)
  - `dataset_version_id` (`UUID`, `NOT NULL`, `FK -> dataset_versions.id ON DELETE CASCADE`)
  - `status` (`VARCHAR(20)`, `NOT NULL`, `CHECK (status IN ('queued', 'running', 'ready', 'failed'))`)
  - `sample_size` (`BIGINT`, `NOT NULL`)
  - `summary_stats` (`JSONB`, `NOT NULL`)
  - `correlations` (`JSONB`, `NULL`)
  - `outlier_summary` (`JSONB`, `NULL`)
  - `auto_insights` (`JSONB`, `NOT NULL`, default `'[]'::jsonb`)
  - `computed_at` (`TIMESTAMPTZ`, `NULL`)
  - `created_at` (`TIMESTAMPTZ`, `NOT NULL`)
- **Constraints:** `UNIQUE (dataset_version_id)`.

### 3.15 `visualizations` (`Version 3`)
- **Purpose:** Saved Plotly chart specifications inside a project.
- **Columns:**
  - `id` (`UUID`, `PK`)
  - `workspace_id` (`UUID`, `NOT NULL`, `FK -> workspaces.id ON DELETE CASCADE`)
  - `project_id` (`UUID`, `NOT NULL`, `FK -> projects.id ON DELETE CASCADE`)
  - `source_type` (`VARCHAR(20)`, `NOT NULL`, `CHECK (source_type IN ('dataset_version', 'saved_query'))`)
  - `dataset_version_id` (`UUID`, `NULL`, `FK -> dataset_versions.id ON DELETE SET NULL`)
  - `saved_query_id` (`UUID`, `NULL`, `FK -> saved_queries.id ON DELETE SET NULL`)
  - `name` (`VARCHAR(160)`, `NOT NULL`)
  - `chart_type` (`VARCHAR(32)`, `NOT NULL`, `CHECK (chart_type IN ('bar', 'line', 'pie', 'scatter', 'histogram', 'donut', 'area', 'box_plot', 'heatmap'))`) *(canonical enum keys `PROPOSED` for all 9 `CONFIRMED` Version 3 chart types)*
  - `chart_config` (`JSONB`, `NOT NULL` — axes, aggregation, labels, palette)
  - `created_by` (`UUID`, `NOT NULL`, `FK -> users.id`)
  - `created_at` (`TIMESTAMPTZ`, `NOT NULL`)
  - `updated_at` (`TIMESTAMPTZ`, `NOT NULL`)
- **Constraints:** Check constraint ensuring `dataset_version_id` or `saved_query_id` matches `source_type`.

### 3.16 `dashboards` & `dashboard_components` (`Version 4`)
- **`dashboards` Purpose:** Saved dashboard containers and global filter definitions.
  - `id` (`UUID`, `PK`), `workspace_id` (`UUID`, `FK`), `project_id` (`UUID`, `FK`), `name` (`VARCHAR(160)`), `description` (`TEXT`), `global_filters` (`JSONB`, default `'[]'`), `created_by` (`UUID`, `FK`), `created_at`, `updated_at`.
- **`dashboard_components` Purpose:** Individual chart widgets or KPI cards placed on a dashboard grid.
  - `id` (`UUID`, `PK`)
  - `workspace_id` (`UUID`, `NOT NULL`, `FK -> workspaces.id ON DELETE CASCADE`)
  - `dashboard_id` (`UUID`, `NOT NULL`, `FK -> dashboards.id ON DELETE CASCADE`)
  - `component_type` (`VARCHAR(24)`, `NOT NULL`, `CHECK (component_type IN ('visualization', 'kpi_card'))`)
  - `visualization_id` (`UUID`, `NULL`, `FK -> visualizations.id ON DELETE SET NULL`)
  - `kpi_config` (`JSONB`, `NULL` — dataset_version_id, metric, aggregation, label)
  - `title_override` (`VARCHAR(160)`, `NULL`)
  - `grid_x` (`INTEGER`, `NOT NULL`), `grid_y` (`INTEGER`, `NOT NULL`), `grid_w` (`INTEGER`, `NOT NULL`), `grid_h` (`INTEGER`, `NOT NULL`)
  - `created_at` (`TIMESTAMPTZ`, `NOT NULL`), `updated_at` (`TIMESTAMPTZ`, `NOT NULL`)
- **Indexes:** `(dashboard_id, grid_y, grid_x)`.

### 3.17 `reports` (`Version 4`)
- **Purpose:** Tracks generated PDF, Excel, and CSV analysis reports.
- **Columns:**
  - `id` (`UUID`, `PK`)
  - `workspace_id` (`UUID`, `NOT NULL`, `FK -> workspaces.id ON DELETE CASCADE`)
  - `project_id` (`UUID`, `NOT NULL`, `FK -> projects.id ON DELETE CASCADE`)
  - `name` (`VARCHAR(160)`, `NOT NULL`)
  - `format` (`VARCHAR(16)`, `NOT NULL`, `CHECK (format IN ('pdf', 'xlsx', 'csv'))`)
  - `status` (`VARCHAR(20)`, `NOT NULL`, `CHECK (status IN ('queued', 'running', 'ready', 'failed'))`)
  - `source_config` (`JSONB`, `NOT NULL` — dataset_version_id, dashboard_id, included sections)
  - `stored_file_id` (`UUID`, `NULL`, `FK -> stored_files.id`)
  - `created_by` (`UUID`, `NOT NULL`, `FK -> users.id`)
  - `created_at` (`TIMESTAMPTZ`, `NOT NULL`), `completed_at` (`TIMESTAMPTZ`, `NULL`)

### 3.18 `analysis_jobs` (`Version 1+`)
- **Purpose:** Unified status tracker for asynchronous ingestion, profiling, cleaning, EDA, and reporting jobs.
- **Columns:**
  - `id` (`UUID`, `PK`)
  - `workspace_id` (`UUID`, `NOT NULL`, `FK -> workspaces.id ON DELETE CASCADE`)
  - `project_id` (`UUID`, `NULL`, `FK -> projects.id ON DELETE CASCADE`)
  - `dataset_id` (`UUID`, `NULL`, `FK -> datasets.id ON DELETE CASCADE`)
  - `job_type` (`VARCHAR(40)`, `NOT NULL`)
  - `status` (`VARCHAR(20)`, `NOT NULL`, `CHECK (status IN ('queued', 'running', 'succeeded', 'failed', 'cancelled'))`)
  - `progress` (`SMALLINT`, `NOT NULL`, default `0`, `CHECK (progress BETWEEN 0 AND 100)`)
  - `parameters` (`JSONB`, `NOT NULL`, default `'{}'::jsonb`)
  - `result_summary` (`JSONB`, `NULL`)
  - `error_code` (`VARCHAR(64)`, `NULL`), `error_message` (`TEXT`, `NULL`)
  - `created_by` (`UUID`, `NOT NULL`, `FK -> users.id`)
  - `started_at`, `finished_at`, `created_at` (`TIMESTAMPTZ`)
- **Indexes:** `(workspace_id, status, created_at DESC)`.

### 3.19 `audit_events` (`Version 1+`)
- **Purpose:** Activity feed and security audit trail (sign-ins, password changes, uploads, cleaning commits, deletions).
- **Columns:**
  - `id` (`UUID`, `PK`)
  - `workspace_id` (`UUID`, `NOT NULL`, `FK -> workspaces.id ON DELETE CASCADE`)
  - `actor_user_id` (`UUID`, `NULL`, `FK -> users.id ON DELETE SET NULL`)
  - `event_type` (`VARCHAR(64)`, `NOT NULL`)
  - `resource_type` (`VARCHAR(40)`, `NOT NULL`)
  - `resource_id` (`UUID`, `NULL`)
  - `metadata` (`JSONB`, `NOT NULL`, default `'{}'::jsonb` — strictly free of passwords/raw data rows)
  - `created_at` (`TIMESTAMPTZ`, `NOT NULL`)
- **Indexes:** `(workspace_id, created_at DESC)`, `(resource_type, resource_id)`.

---

## 4. Future Schema Extensions (`DEFERRED` to Versions 5–7)

> [!NOTE]
> These tables are **not** created in Versions 1–4 migrations. They are reserved in the architecture for future releases:
> - **Version 5 (AI Data Analyst):** `ai_conversations`, `ai_messages` (storing prompt, generated SQL, evidence query run ID, and answer).
> - **Version 6 (ML Lab):** `ml_experiments`, `ml_models` (referencing `dataset_versions.id`, task type, split config, metrics JSONB, artifact `stored_files.id`).
> - **Version 7 (Data Pipelines):** `pipelines`, `pipeline_steps`, `pipeline_runs`.

---

## Related Documents

- [Authorization Design](../05-security/AUTHORIZATION_DESIGN.md)
- [Data Ingestion](./DATA_INGESTION.md)
- [Data Versioning](./DATA_VERSIONING.md)
- [Data Lifecycle](./DATA_LIFECYCLE.md)
