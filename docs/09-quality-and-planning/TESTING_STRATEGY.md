# Testing Strategy

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Testing Requirement) / `PROPOSED` (Tooling & Coverage Pyramid)  

---

## Simple Explanation

A feature is not finished just because a screen looks pretty—it is finished when we **prove with automated tests** that calculations are mathematically right, invalid uploads fail safely, and User B can never sneak into User A's datasets. Our testing strategy checks small building blocks (unit tests), connected workflows (integration tests), security boundaries, speed, and full browser clicks (E2E tests).

---

## 1. Testing Pyramid & Tooling (`PROPOSED`)

| Layer | Tools | Scope | When Run |
|---|---|---|---|
| **Static Checks & Linting** | ESLint, `tsc --noEmit`, Ruff, mypy | Type errors, style, unused code | Every commit / PR |
| **Backend Unit Tests** | `pytest` | Cleaning ops, EDA math, SQL AST validator, CSV formula escaping, type inference | Every commit / PR |
| **Backend Integration Tests** | `pytest` + Test Supabase/PostgreSQL + Temp Storage | Full API endpoints, DB constraints, Next.js gateway / Supabase token verification, DuckDB subprocess execution | Every commit / PR |
| **Frontend Component Tests** | Vitest + React Testing Library (`PROPOSED`) | Design system states (loading/empty/error/success), forms, table pagination | Every PR |
| **End-to-End (E2E) Tests** | Playwright (`PROPOSED`) | Real browser flows: Sign up → Create project → Upload → Clean → SQL → Chart → Export | Pre-release / Staging |

---

## 2. Module-by-Module Test Coverage Requirements (`CONFIRMED`)

### 2.1 Authentication (`Version 1` — `ADR-002.1`)
- Supabase Auth registration + Supabase PostgreSQL user profile, personal workspace, and preferences provisioning; duplicate email returns safe conflict error.
- Password policy tests: enforce **12-character minimum**, support **>= 128-character** passphrases without silent truncation, and verify **Supabase-managed hashing** (no plaintext or custom hash columns).
- Password change requires **current-password verification**, **revokes all other active sessions while safely preserving the current session**, and triggers an appropriate security notification.
- Next.js SSR secure cookie/refresh + gateway forwarding + FastAPI Supabase access-token verification rejects missing, invalid, expired, or revoked tokens with `401`.
- Active Sessions management supports individual session revocation and sign-out of all other devices; Account Deletion initiates the **30-day recovery period**; lost-email recovery tests cover normal email and trusted authenticated-device flows (neutral non-enumerating responses verified).

### 2.2 Authorization & Data Isolation (`Version 1+` — Critical)
- **Every endpoint** returns `401` when unauthenticated.
- Cross-workspace IDOR tests: User B requesting User A's project, dataset, version, cleaning op, saved query, query run, visualization, dashboard, or report download receives `404`/`403` and zero leaked metadata.

### 2.3 File Uploads & Dataset Parsing (`Version 1`)
- Valid `.csv` (UTF-8, semicolon, quoted newlines), `.xlsx` (multi-sheet), `.json` (array & NDJSON) parse into accurate `dataset_columns` and Parquet snapshots.
- Oversized files (`> 50 MB`), renamed executables (`.exe` renamed `.csv`), corrupt JSON, empty files, and `.xlsx` ZIP-bomb fixtures fail cleanly with clear error messages and zero worker crashes.
- Original file SHA-256 checksum remains unchanged after parsing, renaming, downloading, and cleaning; dataset rename, authenticated original download, and deletion cleanup tests pass.

### 2.4 Data Cleaning (`Version 2`)
- All seven essential Version 2 operations—missing value handling (drop, mean, median, mode, constant, forward-fill), deduplication, type casting, column rename, remove unwanted columns, filter rows, and text cleaning—produce exact expected outputs (advanced operations such as outlier handling and split/merge columns will be covered when implemented in later stages).
- Preview matches actual apply counts; invalid casts report parse errors accurately.
- Apply creates `v2` leaving `v1` immutable; Undo restores `v1` active; Redo restores `v2` active.

### 2.5 SQL Engine (`Version 2`)
- Valid `SELECT`, `WITH` CTEs, joins across authorized project datasets, and aggregations return exact expected results.
- Reject multi-statement injections (`; DROP TABLE`), `INSERT`/`UPDATE`/`DELETE`/`CREATE`/`ATTACH`/`COPY`/`PRAGMA`, and unauthorized file-path functions (`read_csv('/etc/passwd')`).
- Long-running synthetic cross-join query terminates cleanly at `30s` timeout and logs `status = 'timeout'` without hanging API requests.

### 2.6 EDA Calculations (`Version 3`)
- Verify mean, median, mode, standard deviation, quartiles, IQR, skewness, Pearson/Spearman correlations, and outlier counts against reference `pandas`/`scipy` assertions on synthetic datasets containing nulls and skewed values.
- Confirm sample size (`n`) and missing-data disclosures match valid non-null counts.

### 2.7 Visualizations, Dashboards & Reports (`Versions 3–4`)
- Aggregation and binning queries for all nine Version 3 chart types (**Bar**, **Line**, **Pie**, **Scatter**, **Histogram**, **Donut**, **Area**, **Box Plot**, **Heatmap**) match exact expected outputs; Scatter sampling caps cleanly with notice.
- Dashboard save/reload preserves layout coordinates and global filter bindings; invalid filter column predicates are rejected safely.
- CSV/Excel/PDF exports accurately reflect selected dataset version and active filters; CSV/Excel outputs neutralize `=`, `+`, `-`, `@` formula prefixes.

### 2.8 Performance & Error Handling
- Paginated `/preview` on a `250,000`-row synthetic dataset responds in `< 500 ms`.
- Simulated storage/DB outage returns structured JSON error envelope with `request_id` (no stack trace leaked).

### 2.9 Future Modules (`Versions 5–7` — `DEFERRED`)
- **Version 5 (AI Analyst):** Prompt-injection test payloads hidden inside CSV cells must never trigger write SQL or unauthorized data reads; verify mocked/live LLM outputs always pass SQL/Python safety validators.
- **Version 6 (ML Lab):** Automated test proving scaler/imputer fit happens *strictly* on `X_train` after split (zero test-set leakage).
- **Version 7 (Pipelines):** Idempotency and retry tests verifying failed pipeline steps recover cleanly without duplicating rows.

---

## Related Documents

- [Acceptance Criteria](./ACCEPTANCE_CRITERIA.md)
- [Security Requirements](../05-security/SECURITY_REQUIREMENTS.md)
- [Development Roadmap](./DEVELOPMENT_ROADMAP.md)
