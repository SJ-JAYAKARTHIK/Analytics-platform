# Product Requirements Document (PRD)

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Core Scope & Navigation) / `PROPOSED` (Detailed Limits & Thresholds)  
**Consolidated From:** Root `docs/PRODUCT_REQUIREMENTS.md` (updated to remove out-of-scope team/pricing items and align with Version 1–7 release plan)

---

## Simple Explanation

The **Product Requirements Document (PRD)** is the official checklist of *what* the software must do and *how well* it must behave. Instead of guessing what buttons or behaviors to build later, developers and designers check this document to verify every module's inputs, outputs, and rules.

---

## 1. Scope Overview

The platform consists of two connected experiences sharing one [Design System](../02-design/DESIGN_SYSTEM.md):
1. **Public Website** — Marketing, product overview, use cases, learning resources, and authentication (`CONFIRMED`).
2. **Main Analytics Application** — Authenticated personal workspace containing core analytical modules (Versions 1–4 `CONFIRMED`) and future intelligence modules (Versions 5–7 `DEFERRED` / long-term roadmap).

See [Strict Scope Restrictions](./PRODUCT_VISION.md#4-strict-scope-boundaries-confirmed) for explicitly excluded capabilities (no Pricing page, no Team/Member management, no enterprise admin dashboards).

---

## 2. Public Website Requirements (`CONFIRMED`)

| Page | Purpose | Key Requirements |
|---|---|---|
| **Home** | Introduce the platform and drive sign-up | Product intro, core workflow (`Upload → Understand → Clean → Query → Analyze → Visualize → Report → Predict`), capability highlights, product preview visual, clear Sign Up CTA. |
| **Features** | Explain platform capabilities | Structured walkthrough of Datasets, Data Cleaning, SQL Lab, Explore Data (EDA), Visualization Studio, Dashboards, Reports, plus clearly labeled upcoming intelligence modules. |
| **Solutions** | Show relevance by user group | Tailored use cases for Students, Data Analysts, Data Scientists, and Business Professionals. |
| **Learning Resources** | Help beginners succeed | Tutorials, step-by-step guides, platform documentation, and beginner analytics concepts. |
| **Authentication** | Account access | Register (name, email, password), Login (email, password), Logout, Change Password (requires current password; revokes other active sessions while preserving current session), Forgot-Password & Reset-Password, Lost-Email Recovery (normal email, trusted authenticated-device, future manual support-assisted `DEFERRED`), Supabase-managed password hashing (`12+` chars min, `>= 128` chars supported), Active Sessions management, 30-day account deletion recovery, and security notifications (`CONFIRMED` via `ADR-002.1`). Email verification on sign-up is `DEFERRED` (not permanently excluded) until an email delivery service is selected and configured. |

> [!IMPORTANT]
> **No Pricing Page:** A Pricing page and subscription/billing flows are explicitly excluded (`CONFIRMED`).

---

## 3. Main Analytics Application Requirements

### 3.1 Overview (`Version 1` — `CONFIRMED`)
- Display **real** counts from the database: total datasets, total projects (never fabricated numbers).
- Display recently opened datasets with quick resume links.
- Display recent user activities (uploads, cleaning runs, saved queries, reports).
- Provide quick-launch cards/buttons to analytical tools (`New Project`, `Upload Dataset`, `Open SQL Lab`, etc.).
- Display a basic data quality summary across the user's datasets (e.g., datasets ready vs. datasets with missing values/warnings).
- Provide helpful empty states for first-time users guiding them to create a project and upload their first dataset.

### 3.2 Projects (`Version 1` — `CONFIRMED`)
- Create new projects with a name, optional description, and optional objective.
- View project list with search/sort and summary counts (datasets, queries, dashboards).
- Rename projects and update descriptions/objectives.
- Archive or permanently delete projects (with explicit confirmation showing what child datasets/artifacts will be removed).
- Organize datasets, cleaning history, saved queries, visualizations, dashboards, and reports within a project.
- View project activity history chronologically.

### 3.3 Datasets (`Version 1` — `CONFIRMED`)
- Upload **CSV**, **Excel (`.xlsx`)**, and **JSON** files (`CONFIRMED`; legacy `.xls` support is `DEFERRED`, not permanently excluded).
- Validate file extension, MIME type, content signature, and size limits before processing.
- Display upload progress and canonical dataset processing statuses (`uploaded`, `queued`, `processing`, `ready`, `failed`) backed by canonical `analysis_jobs` statuses (`queued`, `running`, `succeeded`, `failed`, `cancelled`). Friendly UI labels may differ, but must map to these canonical values.
- Preview dataset rows and columns using server-side pagination (never load multi-million-row datasets into browser memory).
- Display detected column names, inferred data types (`integer`, `float`, `string`, `boolean`, `date`, `datetime`), and basic null counts.
- Rename datasets, download original uploaded files, delete datasets (with explicit confirmation), and search/filter datasets inside projects.
- **Preserve original uploaded files immutably** (`CONFIRMED`).
- Support **dataset versions** whenever cleaning or transformations modify data (`CONFIRMED`), linking derived versions back to the original dataset.

### 3.4 Data Cleaning (`Version 2` — `CONFIRMED`)
Version 2 includes seven essential cleaning operations (`CONFIRMED`):
1. **Handle missing values** (summarize nulls per column; drop rows, drop column, or fill with mean/median/mode/constant/forward-fill).
2. **Remove duplicate rows** (exact or subset-of-columns deduplication).
3. **Change column data types** (safe casting with parse-failure counts reported before applying).
4. **Rename columns** (with non-empty, collision-free name validation).
5. **Remove unwanted columns** (drop selected columns safely).
6. **Filter rows** (keep or remove rows matching beginner-friendly conditions).
7. **Clean text values** (e.g., trim leading/trailing whitespace, normalize case).

- Show a **before-and-after comparison preview** (row count delta, column schema diff, sample affected rows) before committing a new dataset version.
- Support **undo and redo** operations across the cleaning session/version stack.
- **Planned Advanced Cleaning (`DEFERRED` to later development):** Outlier detection/capping/filtering, column splitting by delimiter, and column merging/concatenation remain planned in the product vision for later releases (`Version 2+` / post-initial V2), not permanently removed.

### 3.5 SQL Lab (`Version 2` — `CONFIRMED`)
- SQL editor powered by `JetBrains Mono` with syntax highlighting, line numbers, and basic schema autocomplete.
- Dataset/table and column explorer sidebar scoped to the active project's dataset versions.
- Execute read-only analytical SQL queries via DuckDB (`SELECT`, `WITH` CTEs, joins across project datasets, `GROUP BY`, `ORDER BY`, window functions, aggregations).
- Display results in a paginated table alongside execution status, duration (ms), and row count.
- Record automatic query execution history (`query_runs`).
- Save named queries (`saved_queries`) for reuse inside a project.
- Export query results to CSV (and Excel in Version 4 / `PROPOSED` earlier if lightweight).
- Enforce read-only execution, query timeouts, row limits, and clear beginner-friendly SQL error messages.

### 3.6 Explore Data / EDA (`Version 3` — `CONFIRMED`)
- Compute descriptive statistics per numeric column: count, missing count/%, mean, median, mode, standard deviation, variance, min, max, quartiles (Q1, Q3), IQR, skewness.
- Compute categorical summaries: unique count, top frequencies, mode, missing count/%.
- Analyze distributions (histograms, frequency bars, box plots).
- Analyze relationships and correlations (Pearson/Spearman correlation matrices with heatmap visualization).
- Perform outlier analysis and missing-value pattern analysis.
- Generate an **Automated EDA Summary** highlighting key findings, warnings (e.g., high missingness, constant columns, high skewness), sample sizes, and missing-data handling rules.

### 3.7 Visualization Studio (`Version 3` — `CONFIRMED`)
- Build interactive Plotly charts from any dataset version or saved SQL query result.
- Supported chart types in Version 3 (`CONFIRMED`): **Bar**, **Line**, **Pie**, **Scatter**, **Histogram**, **Donut**, **Area**, **Box Plot**, and **Heatmap**. Keep the interface beginner-friendly; development can proceed incrementally, with all nine chart types in approved Version 3 scope.
- Configure X/Y axes, series grouping/color-by, aggregation (`sum`, `avg`, `count`, `min`, `max`), sorting, and top-N limits.
- Customize chart titles, axis labels, legend visibility, and color palettes aligned with the [Design System](../02-design/DESIGN_SYSTEM.md).
- Interactive hover tooltips, zoom/pan, and toggleable series.
- Save visualizations to a project for reuse in Dashboards and Reports.
- Export charts as PNG/SVG (and interactive HTML `PROPOSED`).

### 3.8 Dashboards (`Version 4` — `CONFIRMED`)
- Create, rename, save, and reopen dashboards inside a project.
- Add multiple saved visualizations and **KPI summary cards** (metric value, label, optional comparison/delta).
- Arrange and resize dashboard components on a responsive grid.
- Configure interactive dashboard-level filters (e.g., date range, category filter) that dynamically refresh connected charts.
- Persist layout definitions and component bindings in PostgreSQL.

### 3.9 Reports (`Version 4` — `CONFIRMED`)
- Generate structured analysis summaries combining dataset context, key statistics, EDA findings, and selected visualizations.
- Present key findings clearly with methodology notes (sample size, dataset version used, filters applied).
- Export reports and underlying data tables to **PDF**, **Excel (`.xlsx`)**, and **CSV**.
- Track report generation status and download history inside the project.

### 3.10 User Settings (`Version 1` — `CONFIRMED`)
Strictly limited to essential personal account settings:
- User profile (display name, email view/update).
- Change password (requires current password verification; enforces `12+` char min and `>= 128` char support; revokes all other active sessions while safely preserving the current session; triggers security notification).
- **Active Sessions management (`CONFIRMED`):** View active sessions, revoke an individual session, and sign out all other devices.
- **Lost-Email / Account Recovery & Security Notifications (`CONFIRMED`):** Support normal email recovery, trusted authenticated-device recovery, future manual support-assisted recovery (`DEFERRED`), and appropriate security notifications.
- **Account Deletion (`CONFIRMED`):** Request account deletion with a **30-day recovery period** before permanent purge.
- Account preferences (default rows per page, date/number format preferences `PROPOSED`).
- Theme preference (`Light` default, `Dark`, and `System` theme saved in User Settings — `CONFIRMED`; dark-mode color tokens `PROPOSED` / `PENDING` design definition).
- Sign out (and revoke current session).

---

## 4. Future Intelligence Modules (`DEFERRED` to Versions 5–7)

> [!NOTE]
> These modules are part of the confirmed long-term vision and architectural planning, **not** initial release functionality. Future features remain documented in the product scope and roadmap; navigation sections are introduced gradually as their implementation stage approaches, and unfinished functional pages or misleading active controls must never be created.

- **AI Data Analyst (`Version 5`):** Natural-language questions over authorized datasets, schema-grounded SQL and Python analysis generation, plain-English explanations, trend/anomaly detection, visualization recommendations, and transparent evidence/SQL inspection.
- **Machine Learning Lab (`Version 6`):** Guided Regression, Classification, and Clustering workflows using Scikit-learn, train/test splitting, baseline algorithm comparison, evaluation metrics, feature importance, and data leakage warnings.
- **Data Pipelines (`Version 7`):** Multi-source data import, visual/stepwise transformation workflows, connected processing steps, scheduled execution, and run/error monitoring.

---

## 5. Non-Functional Requirements (`CONFIRMED` / `PROPOSED` Targets)

| Category | Requirement | Initial Target (`PROPOSED`) |
|---|---|---|
| **Security** | Server-side auth & ownership checks on every endpoint; Supabase-managed password hashing (`12+` chars, `>= 128` chars); Next.js SSR gateway + FastAPI token verification; no client secrets; sanitized filenames; read-only SQL | 100% endpoint coverage; zero cross-user data leaks |
| **Performance** | Fast UI loads, paginated previews, non-blocking heavy jobs | Page shell < 1.5s; preview API < 500ms (`PROPOSED` target, not a guaranteed SLA); SQL default timeout 30s; upload max 50 MB (V1 `PROPOSED`) |
| **Reliability** | Explicit job states, safe retries, zero corruption of original uploads | Immutable original files; atomic version commits |
| **Accessibility** | WCAG 2.1 AA contrast, keyboard navigation, visible focus rings, icon+text status | All core flows keyboard-navigable |
| **Maintainability** | Modular monolith, typed contracts (TypeScript + Pydantic), migrations, automated tests | Strict type checking + CI test suite |
| **Observability** | Structured JSON logs, correlation IDs, health endpoint, safe error messages | Request tracing without logging PII/dataset rows |

---

## 6. Open Decisions Requiring Confirmation

| Decision | Status | Document Reference |
|---|---|---|
| Official product name | `PENDING` | [Project Context](../09-quality-and-planning/PROJECT_CONTEXT.md) |
| Maximum upload file size for Version 1 (proposed 50 MB) | `PROPOSED` | [Data Ingestion](../04-database-and-data/DATA_INGESTION.md) |
| Dark theme color tokens (for Light/Dark/System support) | `PROPOSED` | [Design System](../02-design/DESIGN_SYSTEM.md) |
| Cloud hosting provider and primary region | `PENDING` | [Deployment Architecture](../08-infrastructure/DEPLOYMENT_ARCHITECTURE.md) |
| Email provider and delivery configuration (recovery emails & security notifications) | `PENDING` | [Authentication Design](../05-security/AUTHENTICATION_DESIGN.md) |
| Exact session expiry/refresh settings & immediate session-revocation enforcement | `PENDING` / `PROPOSED` | [Authentication Design](../05-security/AUTHENTICATION_DESIGN.md) |
| JWT signing-key verification/rotation & Supabase RLS / FastAPI auth details | `PENDING` / `PROPOSED` | [Authentication Design](../05-security/AUTHENTICATION_DESIGN.md) |
| Backup retention/deletion handling & account deletion cleanup/retry strategy | `PENDING` / `PROPOSED` | [Data Lifecycle](../04-database-and-data/DATA_LIFECYCLE.md) |
| Legacy `.xls` upload support | `DEFERRED` | [Data Ingestion](../04-database-and-data/DATA_INGESTION.md) |
| Email verification on sign-up & manual support-assisted lost-email recovery | `DEFERRED` | [Authentication Design](../05-security/AUTHENTICATION_DESIGN.md) |
| AI LLM provider and data-privacy retention agreement (Version 5) | `DEFERRED` | [AI Analyst Architecture](../07-future-intelligence/AI_ANALYST_ARCHITECTURE.md) |

---

## Related Documents

- [Feature Catalogue](./FEATURE_CATALOGUE.md)
- [User Journeys](./USER_JOURNEYS.md)
- [Release Plan](./RELEASE_PLAN.md)
- [Acceptance Criteria](../09-quality-and-planning/ACCEPTANCE_CRITERIA.md)
