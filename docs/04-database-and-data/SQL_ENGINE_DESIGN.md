# SQL Engine Design (DuckDB)

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (DuckDB Engine) / `PROPOSED` (Isolated Execution, Limits & Security Guardrails) / `DEFERRED` (Queue Provider & Unsanitized `EXPLAIN`)  

---

## Simple Explanation

**DuckDB** is an analytical SQL engine that runs ultra-fast queries directly over Parquet and CSV files without requiring a separate data warehouse server. Because DuckDB executes inside native C++ memory, running untrusted SQL inside our main web server could block requests, leak local files, or crash the server. Instead, we run every SQL Lab query inside an **isolated temporary process** with strict SQL rules, operating-system sandboxing, concurrency caps, and a hard stopwatch.

---

## 1. Concurrency Evaluation: Isolated Contexts vs. In-Process Shared DB (`PROPOSED`)

Prompt engineering question evaluated: *Should DuckDB run within isolated backend processing contexts for concurrent user workloads?*

### Option A: Single Shared DuckDB File or In-Process FastAPI Execution (Rejected)
- **Single-writer lock:** DuckDB allows only one read-write process on a `.duckdb` file; concurrent API/worker processes fail with lock errors.
- **Event-loop blocking:** C++ query execution blocks FastAPI's async event loop or threadpool workers.
- **Shared memory blast radius:** One runaway cross-join query (`SELECT * FROM a JOIN a`) can exhaust RAM and crash the entire web server for all users.

### Option B: Ephemeral In-Memory DuckDB in Isolated Worker/Subprocess Contexts (`PROPOSED` — Recommended)
- Each SQL execution runs inside an **isolated worker process or bounded subprocess** using an ephemeral `:memory:` DuckDB instance.
- **Backend-Resolved Authorized Views:** Before locking down external access and executing user SQL, the backend resolves the authenticated user's authorized `dataset_versions` in the active project and registers read-only views pointing strictly to backend-resolved paths.
- **Immediate Cleanup:** Once results are fetched (or the query times out/cancels), the process terminates cleanly and temporary files and memory are reclaimed.

### Documented Limitations & Concurrency Controls (`PROPOSED`)
1. **Startup overhead:** Subprocess/worker isolation adds small startup latency per query; simple dataset previews bypass SQL execution and use bounded Parquet row-group slicing ([Data Processing](./DATA_PROCESSING.md)).
2. **Remote object storage security:** Never allow arbitrary URLs or `s3://` paths in user SQL, and never expose S3/storage credentials or `httpfs` network access to user query processes. The backend resolves authorized storage objects (staging them or serving via a restricted local read-through cache scoped to authorized paths) before launching the isolated DuckDB context.
3. **Cross-query temp tables:** Users cannot persist `TEMP TABLE` state across HTTP requests (use `WITH` CTEs or Saved Queries).
4. **Concurrency limits (`PROPOSED` until tested):** Enforce both **global** and **per-user/workspace** concurrent SQL execution limits so one user's queries cannot exhaust execution capacity. *(Note: Background queue-provider selection remains `DEFERRED` per `ADR-005`.)*

---

## 2. SQL Validation, Authorization & Isolation (`PROPOSED`)

```mermaid
flowchart LR
    Q["User SQL String"] --> P["1. Parse AST via sqlglot (DuckDB dialect)"]
    P --> R["2. Allowlist Read-Only SELECT / WITH & Approved Functions"]
    R --> T["3. Verify Tables Against Authorized Project Views (Handle CTEs/Aliases)"]
    T --> L["4. Bind Views -> Lock External Access -> OS Sandbox + Bounded Fetch"]
    L --> E["5. Supervise Execution (Timeout + Process-Group Kill)"]
    E --> O["6. Return Bounded Page + Record query_runs (Auth-Checked)"]
```

### 2.1 Strict AST & Function Validation (`PROPOSED`)
Do **not** rely on keyword/regex matching alone. Parse every query with `sqlglot` (DuckDB dialect) and enforce:
- **Single Read-Only Statement:** Allow only a single `SELECT` or `WITH ... SELECT` statement. Reject multi-statement batches, DDL (`CREATE`, `DROP`, `ALTER`), and DML (`INSERT`, `UPDATE`, `DELETE`, `COPY`, `ATTACH`, `DETACH`, `INSTALL`, `LOAD`, `PRAGMA`, `SET`, `RESET`, `CREATE SECRET`).
- **Explicit Function Allowlist:** Maintain an explicit allowlist of safe scalar, date/string, math, window, and aggregate functions. Reject all unapproved functions and table-valued functions.
- **External & System Function Blocking:** Explicitly reject file/URL readers (`read_csv`, `read_parquet`, `read_json`, `glob`, `httpfs` helpers), extension management, secret access, configuration mutations, and DuckDB system/filesystem introspection functions.
- **`EXPLAIN` Policy (`DEFERRED` by default):** Query plans (`EXPLAIN`) can leak underlying filesystem paths (`read_parquet('/internal/...')`) or infrastructure layout. Keep `EXPLAIN` **deferred** unless a validated, sanitized implementation is demonstrated that guarantees plans reveal zero sensitive paths or internal details.

### 2.2 Dataset Authorization (`CONFIRMED` Principle / `PROPOSED` AST Resolution)
- Resolve accessible datasets **server-side** from the authenticated user's `current_workspace.id` and active project—never trusting client-supplied workspace/file paths.
- Register **only** those authorized project dataset views in the isolated connection.
- Validate every table reference in the `sqlglot` AST against registered authorized view names—correctly accounting for `WITH` CTE names, table aliases, quoted identifiers, and rejecting unapproved schema/catalog qualifiers.
- **Repeat authorization checks** both before query execution and on every subsequent request to retrieve `query_runs` results or export downloads.

### 2.3 DuckDB Hardening & OS/Container Isolation (`PROPOSED`)
> [!IMPORTANT]
> **SQL validation and DuckDB settings alone do not guarantee complete isolation.** Operating-system and container-level isolation is mandatory defense-in-depth.

- **DuckDB Engine Sequence:**
  1. Register backend-authorized read-only views *first* (when engine order requires it before disabling external access).
  2. Immediately enforce `SET enable_external_access = false;` and lock configuration (`SET lock_configuration = true;` where supported) *before* executing untrusted user SQL.
  3. Reject any user SQL attempting to alter DuckDB settings or touch filesystem/network resources.
- **Independent OS / Container Isolation:**
  - Run query processes inside a restricted filesystem view granting read-only access solely to the required authorized dataset files plus one dedicated temporary scratch directory (`0700` permissions).
  - Block access to application secrets, environment credentials, host files, and unrelated users' files.
  - Disable unrestricted outbound network access on the query execution container/context.

### 2.4 Resource Limits, Bounded Fetching & Reliable Termination (`PROPOSED`)
All numeric limits below are **provisional (`PROPOSED`) and must be validated through testing**:
- **Provisional Limits:** `30-second` wall-clock timeout, `512 MB` DuckDB `memory_limit`, `2` threads (plus OS CPU/memory cgroup bounds), temporary-disk quota, `10,000`-row interactive result cap, and max result byte size.
- **Bounded Result Fetching (Preserving Semantics):** Adding `LIMIT` does **not** prevent expensive joins, sorts, or intermediate computation before rows are emitted. Rather than blindly wrapping every SQL statement in `SELECT * FROM (...) LIMIT N`, fetch bounded batches from the cursor (`fetchmany` / Arrow batch cap up to `10,000` rows + truncated indicator) so query semantics remain intact.
- **Cancellation & Process-Group Termination:**
  - Support user-initiated query cancellation.
  - Enforce hard wall-clock timeouts via a process supervisor that terminates the **entire query process group or container** (not merely the Python parent wrapper), confirms termination, and cleans up temporary scratch files so abandoned queries cannot keep consuming resources.

---

## 3. Results, Exports, Query History & Error Handling

### 3.1 Results & Streaming Exports (`PROPOSED`)
- Bound interactive UI pages (`50–200` rows), total cached interactive rows (`10,000`), and response byte sizes.
- Stream large authorized CSV exports in bounded chunks rather than buffering entire exports in memory.
- Enforce workspace/project ownership checks on every `query_runs` retrieval and export download so results can never expose another user's dataset.

### 3.2 Query History & Sensitive Logging Controls (`CONFIRMED` / `PROPOSED`)
- Enforce workspace ownership checks on `query_runs` and `saved_queries` endpoints.
- Never log passwords, session tokens, storage credentials, or query result values.
- **Treat SQL text itself as potentially sensitive** (queries may embed personal names, IDs, or filter literals); avoid emitting raw user SQL into general application logs.
- Record non-sensitive telemetry (`request_id`, `workspace_id`, `status`, `duration_ms`, `row_count`, safe error category) without introducing separate retention policy rules here (see [Data Lifecycle](./DATA_LIFECYCLE.md)).

### 3.3 Safe Error Translation (`PROPOSED`)
Translate internal DuckDB errors into plain-English guidance while recording safe internal failure categories (`AST_REJECTED`, `UNAUTHORIZED_TABLE`, `SYNTAX_ERROR`, `TIMEOUT`, `MEMORY_LIMIT`, `EXECUTION_ERROR`) for debugging—**never** exposing filesystem paths, environment variables, storage credentials, stack traces, or internal infrastructure details:

- `Binder Error: Referenced column "revnue" not found` → `"Column 'revnue' does not exist in table 'sales_v2'. Check the schema explorer for available columns."`
- Disallowed DDL/DML/function → `"SQL Lab is read-only and restricts unsafe functions. Use SELECT or WITH queries with project datasets, or use Data Cleaning to modify data."`
- Timeout (`TIMEOUT`) → `"Query exceeded the 30-second execution limit. Try filtering rows with WHERE or reducing joined data."`
- Memory / size limit → `"Query exceeded provisional memory or result-size limits. Try aggregating or filtering rows before selecting."`

---

## Related Documents

- [Architecture Decisions (ADR-004)](../03-architecture/ARCHITECTURE_DECISIONS.md#adr-004-isolated-duckdb-execution--concurrency-model)
- [Security Requirements](../05-security/SECURITY_REQUIREMENTS.md)
- [Authorization Design](../05-security/AUTHORIZATION_DESIGN.md)
- [Data Processing](./DATA_PROCESSING.md)
- [Data Lifecycle](./DATA_LIFECYCLE.md)
- [AI Safety and Validation](../07-future-intelligence/AI_SAFETY_AND_VALIDATION.md)
