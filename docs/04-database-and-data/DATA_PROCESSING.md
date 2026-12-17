# Data Processing Architecture

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Pandas, NumPy, DuckDB) / `PROPOSED` (Parquet, Targets & Worker Controls) / `DEFERRED` (Queue Provider)  

---

## Simple Explanation

Opening a large spreadsheet directly inside a web browser or inside the web API process would freeze the page or crash the server for everyone. **Data processing** moves heavy work—profiling columns, cleaning rows, computing statistics, and building reports—to background Python workers using **Pandas, NumPy, and DuckDB** under strict memory, time, and disk limits. Processing reads your untouched original upload and writes separate analytical snapshots so your raw file is never modified.

---

## 1. Proposed Performance Targets & Processing Model (`PROPOSED`)

> [!NOTE]
> The durations below are **proposed performance targets, not guaranteed service levels (SLAs)**. Actual runtime depends on hardware, file size, column count, data shape, and concurrent user load. All non-trivial workloads require explicit timeouts and clear failure states.

| Workload Type | Proposed Target | Execution Path |
|---|---|---|
| **Paginated Preview (`GET /preview`)** | `< 500 ms` *(stretch optimization goal: `< 200 ms`)* | Synchronous API read using bounded Parquet row-group slicing and deterministic cursor/keyset pagination |
| **Small Cleaning Preview** | `< 1 s` | Synchronous bounded preview on a limited row slice (e.g., first 5,000 rows) or fast DuckDB dry run |
| **Upload Parsing & Initial Profiling** | `1–30 s` | Asynchronous background job (`analysis_jobs`) with hard timeout |
| **Full Cleaning Commit (`v2+`)** | `1–45 s` | Background job writing a new validated Parquet snapshot + updating `dataset_columns` |
| **SQL Lab Queries** | `0.1–30 s` | Isolated ephemeral DuckDB worker/subprocess with hard timeout |
| **Full EDA / PDF Reports** | `2–60 s` | Background job computing stats/charts and persisting `eda_results` / `reports` |

### Preview Pagination & Determinism (`PROPOSED`)
- Do **not** rely solely on naive `SQL OFFSET` pagination, which degrades on deep pages and can drift if ordering is non-deterministic.
- Prefer **stable cursor/keyset pagination** (ordered deterministically by assigned internal row index / Parquet row-group position) or bounded Parquet row-group reads so pages never duplicate or skip rows.
- **Preview Safety Rules:**
  - Enforce bounded page sizes (e.g., `25–200` rows per page max `PROPOSED`).
  - Truncate ultra-long text cells in preview responses (e.g., `> 500` characters) so browser tables stay responsive.
  - Any dedicated full-cell inspection endpoint must enforce workspace/dataset ownership verification and a strict maximum response-size limit.

---

## 2. Queue-Independent Job Architecture & Job States

### Job Interface & Deferred Queue Selection (`DEFERRED`)
- Background processing does **not** assume Redis, Celery, or any external queue broker exists.
- Define an abstract **processing-job interface** paired with PostgreSQL `analysis_jobs` records so job submission, claiming, and status tracking remain completely independent of the future queue provider (`queue-provider selection DEFERRED`).
- **Simple Initial Execution Concept (`PROPOSED` — Do Not Implement Now):** When asynchronous background workers are introduced, a lightweight Python worker can safely claim `queued` jobs directly from PostgreSQL using row-level locking (`SELECT ... FOR UPDATE SKIP LOCKED`) without introducing Redis or an external broker until workload scale justifies evaluating Celery vs. ARQ (`ADR-005`).

### Canonical Job States (`CONFIRMED`)

All `analysis_jobs` rows use these exact canonical status values (friendly UI labels may differ, but must map directly to them):

| Canonical State | Meaning |
|---|---|
| `queued` | Job record committed in PostgreSQL and awaiting an available worker. |
| `running` | Claimed by a worker; active parsing, profiling, cleaning, EDA, or export in progress. |
| `succeeded` | Output validated, atomically published, and required metadata committed. |
| `failed` | Job encountered a validation, resource, timeout, or system error; safe error reason recorded and temp files cleaned. |
| `cancelled` | Job cancelled by user or superseded before completion; partial artifacts cleaned safely. |

### Job Failure, Idempotency & Atomic Publication (`PROPOSED`)
- Track `status`, `attempt_count`, `started_at`, `finished_at`, `error_code`, and a safe user-facing `error_message` on every `analysis_jobs` row.
- **Write-Validate-Publish Pattern:**
  1. Write derived Parquet output to a **temporary staging location** first.
  2. Validate the written Parquet file (readable footer, expected row count, verified schema) **before publication**.
  3. **Publish atomically** (promote to permanent `stored_files` key + commit PostgreSQL version/metadata) so incomplete or corrupt files are **never** exposed as completed datasets.
- **Idempotent Retries:** Retrying an interrupted job must check existing committed version/job state (via unique constraints/idempotency keys) so retries **cannot create duplicate dataset versions or overwrite already-valid snapshots**.
- **`datasets.status = 'ready'` Gate:** Transition `datasets.status` to `'ready'` **only after** the analytical Parquet snapshot and required metadata (`dataset_versions`, `dataset_columns`) have been validated and successfully published.

---

## 3. Original Preservation & Safe Parquet Conversion (`PROPOSED`)

### Immutable Originals vs. Derived Snapshots (`CONFIRMED` Principle / `PROPOSED` Format)
- Processing **never** modifies or overwrites the original uploaded file (`original_upload` in `stored_files`).
- Workers read the immutable original (`.csv`, `.xlsx`, `.json`), normalize chunks safely, and write a separate ZSTD-compressed **Apache Parquet** snapshot (`analytical_parquet`) linked to `dataset_versions`.

### Safe Schema Conversion Before Parquet Writing (`PROPOSED`)
Before committing any Parquet snapshot:
1. **Integer Range & Overflow Checks:** Validate integer bounds; promote to 64-bit integer or fall back safely to decimal/string if values exceed safe integer range—never silently overflow.
2. **Decimal Precision:** Preserve high-precision decimal/numeric accuracy rather than silently truncating or introducing binary-float rounding errors where exact decimal precision is required.
3. **Timestamp & Timezone Fidelity:** Preserve explicit timezone offsets or normalize consistently to UTC while recording timezone semantics cleanly.
4. **Null vs. Empty String Distinction:** Distinguish true `null` from empty string `""` strictly according to configured ingestion null-marker rules.
5. **Mixed-Type Fallback:** Columns containing incompatible mixed values (e.g., numbers mixed with free text beyond configured null markers) fall back safely to `string` instead of silently dropping non-matching values.
6. **Post-Write Schema Verification:** Read back and verify the written Parquet file's column names and Arrow/Parquet types against the expected metadata schema before publishing.

---

## 4. Column Profiling Rules (`Version 1`)

For every column in a newly processed `dataset_version`:
1. Count total rows and `null_count`.
2. **Configurable Distinct-Count Thresholds:** Compute exact `distinct_count` only below a configurable row/cardinality threshold; on large datasets, use approximate distinct estimation (e.g., HyperLogLog / DuckDB `APPROX_COUNT_DISTINCT`) by default to avoid expensive memory-heavy exact distinct scans.
3. Collect a bounded number of non-null `sample_values` (e.g., up to `5` values), truncating long strings safely (e.g., max `120` characters).
4. **Never log `sample_values`** or raw row contents in server/worker logs.
5. **Ownership Check:** Enforce authenticated workspace/dataset ownership on every API access to `dataset_columns` and profiling summaries.

---

## 5. Authorization, Isolation & Resource Protections (`PROPOSED`)

### Ownership & Workspace Isolation (`CONFIRMED` / `PROPOSED`)
- Verify dataset and workspace ownership **before** dispatching or executing any processing job.
- Isolate each job inside an OS-created secure temporary directory (`tempfile.mkdtemp`) scoped strictly to that job—**never** construct temporary paths using user-supplied filenames or untrusted components.
- Enforce path isolation so one job cannot read, list, or overwrite another job's temporary or permanent files.

### Resource Limits & Crash Recovery (`PROPOSED` — Validate Through Testing)
- **Concurrency Caps:** Enforce both **global worker concurrency limits** and **per-user/workspace concurrency limits** so one user's batch of uploads cannot starve other users.
- **Bounded Resources per Job:** Enforce provisional limits for **CPU, memory, wall-clock execution time, temporary-disk usage, and maximum output file size**, validated through load testing.
- **Orphan & Crash Cleanup:** Do not rely solely on Python `finally` blocks (which do not run on `SIGKILL` or OOM crashes). Run a startup/periodic **abandoned temporary-directory sweeper** that safely deletes stale scratch directories belonging to terminated or expired jobs.

---

## Related Documents

- [Data Ingestion](./DATA_INGESTION.md)
- [Data Versioning](./DATA_VERSIONING.md)
- [SQL Engine Design](./SQL_ENGINE_DESIGN.md)
- [EDA Engine](../06-analytics/EDA_ENGINE.md)
- [Data Cleaning Engine](../06-analytics/DATA_CLEANING_ENGINE.md)
