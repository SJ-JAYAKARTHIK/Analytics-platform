# Acceptance Criteria

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Release Quality Gates)  

---

## Simple Explanation

**Acceptance criteria** are exact "Pass / Fail" checklists for every module. Before moving from one version to the next, we test every item below in the real app and automated test suite. If a criterion fails, that feature is not marked done.

---

## Phase 1 Foundation — Development Environment & Baseline Health
- [ ] Next.js App Router (`frontend/src/`), React, TypeScript, Tailwind CSS, and ESLint scaffolded and building cleanly with zero type/lint errors.
- [ ] FastAPI modular monolith skeleton (`backend/app/`) with `/health/live` and `/health/ready` operational and native Windows Python 3.12 `venv` / dev commands verified.
- [ ] Code quality checks (`eslint`, `tsc --noEmit`, `ruff`, `mypy`, `pytest`) run and pass with initial automated health tests and zero committed secrets or business features.

---

## Version 1 — Foundation, Public Site, Auth, Overview, Projects & Datasets

### Public Website & Authentication
- [ ] Home, Features, Solutions, and Learning Resources pages render cleanly with shared design tokens (`#315CEB`, `#F7F9FC`, `Inter`) and **no Pricing page**.
- [ ] User can register (name, email, password), log in, change password in Settings (requiring current-password verification, applying rate limiting, and revoking other active sessions while safely preserving the current session via refresh/rotation), use lost-email recovery (normal email & trusted authenticated-device secure email change after additional identity verification notifying old and new emails where possible, never recovering based only on username or email; manual support-assisted recovery `DEFERRED`), and log out via **Supabase Auth + Supabase PostgreSQL** (`ADR-002.1`); password policy enforces **12-character minimum**, supports **>= 128 characters** without silent truncation, and Supabase manages password hashing (email verification `DEFERRED` until email delivery service configured).
- [ ] Next.js uses **Supabase SSR** integration with secure cookies and session refresh and acts as the gateway to FastAPI; FastAPI verifies Supabase access tokens and enforces workspace ownership, blocking unauthenticated requests (`401` / redirect to Sign In).

### Overview & User Settings
- [ ] Overview displays real project count, dataset count, recently opened datasets, recent activity, quick actions, and data quality summary (zero fabricated numbers).
- [ ] Empty state guides new users with 0 projects/datasets cleanly.
- [ ] User Settings includes profile, change password (with current-password verification, rate limiting & security notification), **Active Sessions management** (listing device type, browser, approximate location only when reliably available, last active time, current session indicator, individual session revocation, sign-out of all other devices, and fast revocation), recovery options, **Account Deletion (30-day recovery period)** (requiring identity verification and final confirmation, disabling access immediately, revoking active sessions, permitting 30-day cancellation, and permanently deleting auth records, app records, and uploaded files after 30 days with completion notification), account preferences, theme preference (**Light** [default], **Dark**, and **System** persisted cleanly), and sign out—with no team/member/admin menus.

### Projects & Datasets
- [ ] User can create, rename, edit description/objective, archive, and delete projects (with destructive confirmation modal), and view project history.
- [ ] User can upload valid `.csv`, `.xlsx`, and `.json` files (`.xls` `DEFERRED`), track canonical dataset (`uploaded`, `queued`, `processing`, `ready`, `failed`) and job (`queued`, `running`, `succeeded`, `failed`, `cancelled`) statuses, and see clear errors on invalid/oversized files.
- [ ] User can preview datasets, rename datasets, download untouched original files, and delete datasets (with destructive confirmation modal).
- [ ] Original uploaded file is preserved immutably; column names, types, and null counts appear accurately.
- [ ] Paginated preview handles `100,000+` row datasets smoothly without freezing the browser.
- [ ] Cross-user access tests confirm User B cannot view, modify, or download User A's projects or datasets.

---

## Version 2 — Data Cleaning & SQL Lab

### Data Cleaning
- [ ] Missing values and exact/subset duplicate rows are detected accurately per column/dataset.
- [ ] User can run all seven essential Version 2 operations: handle missing values, remove duplicate rows, change column data types, rename columns, remove unwanted columns, filter rows, and clean text values.
- [ ] Before-and-after comparison preview displays affected counts and sample rows *before* saving.
- [ ] Applying changes creates a new `dataset_version` (`v2`) leaving `v1` unchanged; **Undo** and **Redo** switch active versions reliably.

### SQL Lab
- [ ] SQL editor uses `JetBrains Mono`, highlights syntax, and displays project datasets/columns in the schema explorer.
- [ ] Valid `SELECT` / `WITH` queries execute in isolated DuckDB contexts, returning paginated results, duration (ms), and row count.
- [ ] Query history records every run (`succeeded`, `failed`, `timeout`, `cancelled`); users can save/reopen named queries, cancel running queries, and export results to CSV.
- [ ] Non-read-only SQL (`DROP`, `DELETE`, `INSERT`, `COPY`, `ATTACH`) and external file probes are rejected; timeouts terminate cleanly at limit.

---

## Version 3 — Explore Data (EDA) & Visualization Studio

### Explore Data (EDA)
- [ ] Descriptive statistics (mean, median, mode, std dev, min/max, quartiles, skewness), distributions, correlations, outlier summary, and missingness summary match verified reference outputs.
- [ ] Automated EDA summary lists plain-English findings alongside explicit sample size (`n`) and missing-data rules.

### Visualization Studio
- [ ] Users can create all nine interactive Plotly chart types (**Bar**, **Line**, **Pie**, **Scatter**, **Histogram**, **Donut**, **Area**, **Box Plot**, **Heatmap**) from dataset versions or saved queries in a beginner-friendly interface.
- [ ] Users can customize columns, aggregations, titles, axis labels, and colors, save visualizations to a project, and export PNG/SVG.

---

## Version 4 — Dashboards & Reports

### Dashboards
- [ ] Users can create dashboards, add multiple saved visualizations and KPI cards, arrange/resize widgets, and save/reopen layouts.
- [ ] Interactive dashboard filters dynamically re-query connected charts and KPI cards using real backend data.

### Reports
- [ ] Users can generate analysis summaries containing executive summary, dataset metadata, statistics, charts, findings, conclusions, and user-authored recommendations, preview the report, and export **PDF**, **Excel (`.xlsx`)**, and **CSV** (with formula-injection protection).
- [ ] Report downloads require authentication and ownership verification (no public unauthenticated URLs).

---

## Future Releases (`Versions 5–7` — `DEFERRED`)

- **Version 5 (AI Data Analyst):** Answers reference real verified SQL/Python execution outputs; generated SQL is inspectable; prompt injections inside data cells fail safely; facts are separated from interpretation.
- **Version 6 (ML Lab):** Train/test split executes before preprocessing fit (no data leakage); regression/classification/clustering metrics and feature importance persist alongside model limitations.
- **Version 7 (Data Pipelines):** Multi-step workflows run on schedule, retry idempotently without data corruption, and surface step-level failure logs.

---

## Related Documents

- [Testing Strategy](./TESTING_STRATEGY.md)
- [Release Plan](../01-product/RELEASE_PLAN.md)
- [Development Roadmap](./DEVELOPMENT_ROADMAP.md)
