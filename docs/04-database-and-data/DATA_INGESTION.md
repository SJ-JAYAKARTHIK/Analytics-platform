# Data Ingestion Architecture

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (CSV, XLSX, JSON Support) / `PROPOSED` (Limits, Parsing & Parquet Rules) / `DEFERRED` (Queue Provider)  

---

## Simple Explanation

When a user uploads a spreadsheet or JSON file, **data ingestion** acts as the safety gate, validator, and translator. First, it checks that the upload is authorized, within size limits, and structurally safe (not corrupted or a disguised archive bomb). Next, it saves an untouched private copy of the original file and records metadata in PostgreSQL. Finally, a background job streams and parses the rows into an analytical snapshot (proposed Parquet format) while safely detecting column names and data types.

---

## 1. Supported File Formats (`CONFIRMED`)

| Format | Extensions | Version | Parsing Strategy (`PROPOSED`) | Key Format Rules |
|---|---|---|---|---|
| **CSV / TSV** | `.csv` | `Version 1` (`CONFIRMED`) | Streaming / chunked parser (`pyarrow.csv` / chunked `pandas`) | Auto-detect delimiter (`,`, `;`, `\t`). Prefer **UTF-8** (including UTF-8 BOM); if fallback decoding (e.g., `latin-1`) is used, surface a **decoding warning** to the user. |
| **Excel** | `.xlsx` | `Version 1` (`CONFIRMED`) | `openpyxl` (`read_only=True` streaming) | Allows **sheet selection** when multiple non-empty sheets exist; records selected sheet name in dataset metadata. Rejects encrypted workbooks. Reads cached formula results safely. |
| **JSON** | `.json` | `Version 1` (`CONFIRMED`) | Streaming `json` / line-by-line NDJSON parser | Supports JSON arrays of objects (`[{...}]`) and NDJSON. Handles inconsistent object fields across rows, bounded nested objects, and strict nesting-depth caps. |
| **Legacy Excel** | `.xls` | `DEFERRED` | — | Intentionally deferred (not permanently excluded); initial release requires `.csv`, `.xlsx`, and `.json`. |

### Excel (`.xlsx`) Sheet & Formula Rules (`PROPOSED`)
- **Multiple Non-Empty Sheets:** Inspect workbook sheet names during validation; default to the first non-empty sheet or let the user pick a sheet when multiple non-empty sheets exist, and persist `selected_sheet` in `dataset_versions.ingestion_metadata` (`PROPOSED`).
- **Formula Cells:** Open workbooks with `data_only=True` to read cached calculated values without executing Excel macros/formulas. If a formula cell lacks a cached calculated value (`None`), record it as `null` and surface a warning summary (`"N formula cells had no cached values and were imported as empty"`) rather than guessing or executing untrusted formulas.

### JSON Structure Rules (`PROPOSED`)
- **Supported Shapes:** Top-level JSON array of objects (`[{...}, {...}]`) and Newline-Delimited JSON (NDJSON). Top-level primitives or incompatible structures are rejected safely.
- **Inconsistent Fields:** Compute the union of object keys encountered (enforcing the column cap during streaming); absent keys in individual objects become `null`.
- **Nested Values & Depth Cap:** Enforce a maximum JSON nesting depth (e.g., `10` levels `PROPOSED`) to block deeply nested DoS payloads. Flatten shallow 1-level nested objects (`user.city`) or serialize deeper nested objects/arrays cleanly as JSON strings (`string` type) based on dataset configuration.

---

## 2. Recoverable Upload Workflow & Processing States

### Canonical Upload & Processing States (`CONFIRMED` Statuses)

Dataset records use the exact canonical dataset statuses (`uploaded`, `queued`, `processing`, `ready`, `failed`), and background ingestion tasks use canonical `analysis_jobs` statuses (`queued`, `running`, `succeeded`, `failed`, `cancelled`). Friendly UI labels may differ, but must map directly to these canonical values:

| Canonical `datasets.status` | Canonical `analysis_jobs.status` | Meaning |
|---|---|---|
| `uploaded` | — | Request bytes streamed to temporary staging, size/checksum validated, and original upload stored safely before job dispatch. |
| `queued` | `queued` | File validated, immutable original stored, and dataset/version/job records committed; waiting for processing. |
| `processing` | `running` | Worker/processor is streaming rows, enforcing row/column limits, inferring schema, and writing the analytical snapshot (`PROPOSED` Parquet). |
| `ready` | `succeeded` | Schema metadata persisted, analytical snapshot atomically committed, and dataset ready for preview and analysis. |
| `failed` | `failed` | Upload, validation, or processing failed safely; user-facing safe error recorded and temporary/unreferenced files cleaned up. |

### Recoverable Ingestion Pipeline

```mermaid
flowchart TD
    A["Client Multipart Upload"] --> B["1. Auth & Project Ownership Check"]
    B --> C["2. Stream to Temp Staging (Max Bytes + SHA-256)"]
    C --> D["3. Validate Structure (Ignore Browser MIME)"]
    D --> E["4. Copy/Move Validated Original to Immutable Private Key (uploaded)"]
    E --> F["5. Tx: Insert Dataset + v1 + Job (queued)"]
    F --> G["6. Job Interface Dispatches Streaming Parser (processing / running)"]
    G --> H["7. Atomic Parquet Snapshot (PROPOSED) + Schema -> ready / succeeded"]
    C -- Error --> X["Mark failed + Clean Temp/Orphan Files"]
    D -- Error --> X
    E -- Error --> X
    F -- Error --> X
    G -- Error --> X
```

### Why PostgreSQL and Storage Require Recovery & Cleanup
- PostgreSQL and object storage (local disk or S3) **do not share a single ACID transaction**.
- If writing the permanent object succeeds but the PostgreSQL commit fails (or vice versa), an orphan file or dangling upload record could remain.
- Therefore:
  1. Never mark a dataset `queued` or expose a `dataset_version` until **both** the permanent storage write and the PostgreSQL transaction succeed.
  2. On any failure during steps 2–7, mark the dataset/job `failed`, delete temporary staging files in a `finally` block, and enqueue/run safe orphan cleanup for any unreferenced storage key.
  3. Run a periodic reconciliation check (`PROPOSED`) for stale temporary/staging records and unreferenced staging objects.

### Background Job Interface (`DEFERRED` Queue Provider)
- Per `ADR-005`, **do not introduce Redis, Celery, or another queue dependency** during initial scaffolding (`queue-provider selection DEFERRED`).
- Define an abstract backend interface (`IngestionJobDispatcher` accepting `job_id`, `workspace_id`, `dataset_version_id`) that reads/updates `analysis_jobs` in PostgreSQL independently of the future execution mechanism (in-process dev runner initially, durable queue later).

---

## 3. Validation, Resource Limits & Security Guardrails (`PROPOSED`)

### Provisional Limits (`PROPOSED` — Must Be Validated Through Testing)
1. **Max Upload File Size (Version 1):** `50 MB` per file (enforced *during* streaming before full disk write).
2. **Row / Column Caps (Version 1):** `1,000,000` rows and `500` columns max per file, **enforced incrementally during streaming/parsing**—aborting immediately if exceeded rather than loading the entire file into RAM first.
3. **Worker Resource Limits:** Run parsing under bounded memory, CPU, and execution-time limits, cleaning temporary directories reliably after success or failure.

### File Structure & Security Validation
- **Never Trust Browser MIME Types:** Ignore client-sent `Content-Type` headers as security proof; validate actual file contents.
- **CSV / JSON Text Validation:** CSV and JSON formats do **not** have reliable magic-byte signatures. Verify valid supported text encoding (preferring UTF-8; flagging fallback decoding) and parseable CSV/JSON syntax, rejecting binary payloads safely.
- **XLSX Archive & XML Hardening:**
  - Verify `.xlsx` ZIP signature (`PK`) and expected OOXML archive structure.
  - Validate ZIP **entry count**, **compressed vs. uncompressed sizes**, and **decompression ratio** before extraction (blocking ZIP bombs).
  - Reject **encrypted/password-protected** or corrupt `.xlsx` files safely.
  - Keep **XML external entity (XXE) processing disabled** in XML/OOXML parsers.
- **Private Storage & Authorization (`CONFIRMED`):**
  - Store all files under randomized non-guessable keys (`workspaces/{workspace_id}/originals/{uuid}`), never user-supplied filenames.
  - **No public access** to original uploads or analytical snapshots; enforce server-side authentication and workspace/project ownership checks on every dataset and file access.

### Duplicate Upload Behavior (`PROPOSED`)
- Always compute and store the **SHA-256 checksum** of uploaded bytes.
- **Do not automatically merge or deduplicate datasets** when two uploads share the same SHA-256 checksum: identical file bytes do not mean the user wants one shared dataset (they may want separate project copies, experiments, or independent cleaning histories).
- Optionally surface a non-blocking informational note if the same checksum already exists in the project.

### CSV / Excel Formula-Injection Protection on Export (`PROPOSED`)
- **Never modify the preserved original uploaded file.**
- When **exporting** text cells to CSV or Excel, neutralize dangerous leading formula characters (`=`, `+`, `-`, `@`, `\t`, `\r`), **including cells where leading whitespace or control characters precede a formula trigger** (e.g., `" =CMD..."`, `"\t+1..."`).
- **Do not corrupt legitimate negative numeric values** (e.g., `-42.50` in numeric columns stays a real number).

---

## 4. Header Normalization & Type Inference (`PROPOSED`)

### Column Names & Unique SQL Identifiers
- Preserve exact sanitized display headers in `dataset_columns.column_name` (trimming whitespace, filling blank headers as `column_1`, `column_2`, and disambiguating duplicate display names).
- Generate `sql_identifier` (lowercase ASCII snake_case), escape SQL reserved keywords (e.g., `select` → `select_col`), and **re-check uniqueness after normalization and reserved-word handling** (e.g., `"Order Date"` and `"order_date"` → `order_date`, `order_date_2`) so every column has a collision-free SQL name.

### Conservative Type Inference & Precision Rules
1. **Original Untouched:** Type inference describes the analytical snapshot (`PROPOSED` Parquet) while the raw original file remains byte-for-byte unchanged.
2. **Configurable Null Markers:** Normalize configured null markers (default `""`, `"NA"`, `"N/A"`, `"null"`, `"None"`) and **report** the configured markers and conversion counts in `dataset_versions.ingestion_metadata` (`PROPOSED`).
3. **Preserve String Identifiers:** Avoid converting identifier-like values with leading zeros (e.g., `"00123"`, ZIP codes, SKU codes) into integers `123` automatically; keep leading-zero numeric strings as `string`.
4. **Conservative Date Handling:** Parse unambiguous ISO-8601 dates/timestamps automatically, but handle **ambiguous dates** (e.g., `01/02/2025` — MM/DD vs. DD/MM) conservatively as `string` with a cleaning suggestion rather than guessing silently.
5. **Decimal Precision:** Avoid silent decimal precision loss (use 64-bit float or exact `decimal`/string preservation where high precision would otherwise truncate).
6. **Recorded Types:** Persist every column's inferred type (`integer`, `float`, `string`, `boolean`, `date`, `datetime`) in `dataset_columns`.

### Dataset vs. Dataset-Version Metadata Storage (`PROPOSED`)
To avoid duplicating dedicated columns in [Database Design](./DATABASE_DESIGN.md):
- **Dataset level (`datasets` + `stored_files`):** Holds logical identity (`name`), `source_format` (`csv`, `xlsx`, `json`), and immutable upload attributes (`stored_files.original_filename`, `size_bytes`, `sha256_checksum`).
- **Version level (`dataset_versions.ingestion_metadata` `JSONB`):** Holds upload- and processing-specific details for `v1` (`selected_sheet`, `detected_encoding`, `encoding_fallback_warning`, `null_markers`, `null_marker_conversion_counts`, `parser_info`, `ingestion_warnings`, and `processing_metadata`).

---

## 5. Error States & Safe User Feedback

All user-facing error messages must be clear and actionable—**never** exposing raw stack traces, internal filesystem paths, SQL snippets, or secrets.

| Failure Category | User-Facing Message Pattern |
|---|---|
| Oversized file (`> 50 MB`) | `"File exceeds the 50 MB upload limit. Try splitting the file or removing unused columns."` |
| Unsupported format | `"Unsupported file format. Please upload a .csv, .xlsx, or .json file."` |
| Empty file / no data rows | `"This file contains no data rows to analyze."` |
| Malformed CSV / text encoding | `"Could not parse CSV structure cleanly. Check delimiter formatting or UTF-8 encoding."` |
| Fallback encoding used (warning) | `"Warning: Non-UTF-8 characters were decoded using fallback encoding; verify special characters."` |
| Encrypted / corrupt `.xlsx` | `"This Excel workbook is encrypted or corrupted and cannot be imported. Save an unencrypted .xlsx copy and retry."` |
| Archive / ZIP-bomb guard triggered | `"The Excel archive exceeded safety limits (entry count or uncompressed size) and was rejected."` |
| Row or column limit exceeded | `"Dataset exceeds current processing limits (1,000,000 rows or 500 columns)."` |
| Malformed JSON / nesting depth | `"Invalid JSON structure or nesting depth exceeded supported limits. Provide a valid JSON array of objects or NDJSON."` |
| Processing timeout / memory limit | `"Dataset processing exceeded time or memory limits. Try a smaller subset or fewer columns."` |
| Storage or database failure | `"We could not save your upload due to a temporary system error. Any partial upload was cleaned up; please retry."` |
| Duplicate file checksum (notice) | `"Note: A file with identical content already exists in this project. This upload was saved as a separate dataset."` |

---

## Related Documents

- [Data Processing](./DATA_PROCESSING.md)
- [Data Versioning](./DATA_VERSIONING.md)
- [Database Design](./DATABASE_DESIGN.md)
- [Security Requirements](../05-security/SECURITY_REQUIREMENTS.md)
- [Testing Strategy](../09-quality-and-planning/TESTING_STRATEGY.md)
