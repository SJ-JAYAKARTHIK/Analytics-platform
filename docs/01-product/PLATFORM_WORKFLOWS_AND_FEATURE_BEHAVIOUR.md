# Platform Workflows and Feature Behaviour

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Document:** Platform Workflows and Feature Behaviour  
**Status:** `CONFIRMED` (Core Workflow, Approved Decisions 1–7, Navigation & Scope Rules) / `PROPOSED`, `PENDING` & `DEFERRED` (Unresolved Details Noted Per Section)  
**Stage:** Product Planning / Pre-Implementation  

---

## Simple Explanation

This document explains how the entire Analytics Platform feels and behaves from a user's point of view—how you move through the navigation menu, what you see and can click on every screen, how data flows safely from upload to cleaning, SQL, EDA, charts, dashboards, and reports, and how the platform keeps track of which dataset version created each result. It complements the [Feature Catalogue](./FEATURE_CATALOGUE.md), [User Journeys](./USER_JOURNEYS.md), and [UI/UX Specifications](../02-design/UI_UX_SPECIFICATIONS.md) without replacing existing architecture or security contracts.

---

## 1. Purpose

This document defines how users navigate the Analytics Platform, how each feature works, what actions users can perform, and how information flows between features.

- The platform must be beginner-friendly while remaining genuinely useful for students, data analysts, data scientists, and business professionals.
- The product must feel like **one connected analytics workspace**, not a collection of unrelated tools.
- Existing `CONFIRMED` architecture and security decisions remain governed by their respective architecture and security documents.

---

## 2. Core Product Workflow (`CONFIRMED`)

The primary analytical workflow is:

**Upload → Understand → Clean → Query → Analyze → Visualize → Report → Predict**

```mermaid
flowchart LR
    UP["Upload"] --> UN["Understand"]
    UN --> CL["Clean"]
    CL --> QU["Query"]
    QU --> AN["Analyze (EDA)"]
    AN --> VZ["Visualize"]
    VZ --> RP["Report"]
    RP --> PR["Predict (Future)"]
```

- Users can move between these stages freely. The workflow is a **recommended journey, not a mandatory linear sequence**.
- For example, users may return to **Data Cleaning** after spotting an unexpected result in **SQL Lab**, or create several visualizations and reports from the same dataset version.

---

## 3. Main Navigation Structure (`CONFIRMED`)

The authenticated application uses a collapsible left sidebar (`248px` expanded / `72px` collapsed) and a `64px` top bar, organized into clearly named groups (see [Information Architecture](../02-design/INFORMATION_ARCHITECTURE.md)).

### 3.1 Workspace
1. **Overview** (`Version 1`)
2. **Projects** (`Version 1`)
3. **Datasets** (`Version 1`)

### 3.2 Data Preparation
4. **Data Cleaning** (`Version 2`)
5. **SQL Lab** (`Version 2`)

### 3.3 Analytics
6. **Explore Data (EDA)** (`Version 3`)
7. **Visualization Studio** (`Version 3`)
8. **Dashboards** (`Version 4`)
9. **Reports** (`Version 4`)

### 3.4 Intelligence — Later Releases (`DEFERRED`)
10. **AI Data Analyst** (`Version 5`)
11. **Machine Learning Lab** (`Version 6`)
12. **Data Pipelines** (`Version 7`)

### 3.5 User Settings (`Version 1`)
- **Profile** (view/update display name and email)
- **Change Password** (requires current-password verification; `12+` char min, `>= 128` chars supported; revokes all other active sessions while safely preserving the current session; triggers security notification)
- **Active Sessions** (view active sessions, revoke an individual session, sign out all other devices)
- **Account Recovery & Security Notifications** (normal email recovery, trusted authenticated-device recovery, future manual support-assisted recovery `DEFERRED`, and security notifications)
- **Account Deletion** (`30-day` recovery period before permanent purge)
- **Account Preferences** (basic display preferences)
- **Theme Preference** (`Light` default, `Dark`, and `System` theme saved in User Settings — `CONFIRMED`)
- **Sign Out**

> [!NOTE]
> **Gradual Feature & Navigation Introduction (`CONFIRMED`):** Future features (`Versions 5–7`, and unreleased earlier-version modules during active development) remain fully documented in the product scope and roadmap—they are **never** permanently deleted. Navigation sections are introduced gradually as their implementation stage approaches. Never create unfinished functional pages or misleading active controls for unimplemented modules.

---

## 4. Feature Behaviour

### 4.1 Overview (`Version 1`)

**Purpose:** The starting page after sign-in. It helps users understand their workspace and quickly continue their work.

**What users see:**
- Welcome message.
- Project count (real database count).
- Dataset count (real database count).
- Recent projects.
- Recently uploaded or opened datasets.
- Recent activity.
- Basic data-quality summary.
- Quick actions.

**Actions users can perform:**
- Create Project.
- Upload Dataset.
- Open Project.
- View Datasets.
- Continue Recent Work.

**Step-by-step behaviour:**
1. After sign-in, the platform loads workspace metrics belonging strictly to the signed-in user.
2. If the workspace is empty, the page displays an empty-state guide explaining how to create a project and upload a first dataset.
3. Selecting a project opens that project's workspace; selecting a dataset opens its dataset details or preview.
4. Clicking a quick action opens the appropriate project creation or dataset upload flow.

**Design direction:** Keep Overview simple and useful. Detailed charts and advanced analytics belong in the dedicated Analytics sections.

---

### 4.2 Projects (`Version 1`)

**Purpose:** Organize related datasets and analytics work into a central container.

**What users see:**
- Project name.
- Description.
- Objective.
- Creation and update dates.
- Associated datasets.
- Saved queries (`Version 2+`).
- Visualizations (`Version 3+`).
- Dashboards (`Version 4+`).
- Reports (`Version 4+`).
- Relevant project activity or history.

**Actions users can perform:**
- Create Project.
- Open Project.
- Rename Project.
- Edit Description (and Objective).
- Search and Sort.
- Archive or Delete Project.

**Step-by-step behaviour:**
1. User opens **Projects** and searches/sorts existing projects or clicks **Create Project**.
2. User enters project name, optional description, and optional objective, then saves.
3. Opening a project displays its associated datasets and analytical artifacts (queries, charts, dashboards, reports, and history).
4. Users can upload and manage datasets directly inside a project; analysis outputs remain linked to their source project.
5. Deleting a project triggers an explicit confirmation dialog explaining what child datasets and analytical outputs will be affected.
6. Project ownership is verified on the server on every request (`ADR-006`).

---

### 4.3 Datasets (`Version 1`)

**Purpose:** Upload, inspect, version, and manage tabular data.

**Supported initial formats:** CSV, XLSX, and JSON (`CONFIRMED`). Legacy `.xls` support is `DEFERRED` (not permanently excluded).

**What users see:**
- Dataset name.
- Original filename.
- File format.
- Row and column counts (plus detected column names and types).
- Upload date.
- Processing status (`uploaded`, `queued`, `processing`, `ready`, `failed`; backed by `analysis_jobs` statuses `queued`, `running`, `succeeded`, `failed`, `cancelled`). Friendly UI labels may differ, but must map to these canonical values.
- Data-quality status.
- Version information (`v1 (Original)`, `v2`, ...).
- Server-side paginated data preview.

**Actions users can perform:**
- Upload Dataset.
- Preview Data (paginated rows and schema).
- Search and Sort.
- Rename Dataset (`CONFIRMED`).
- View Dataset Details.
- View Versions.
- Download Original (`CONFIRMED`).
- Delete Dataset (`CONFIRMED`).

**Upload behaviour (step by step):**
1. User chooses a project.
2. User selects a supported file (`.csv`, `.xlsx`, or `.json`).
3. Platform validates the file extension, content signature, and upload limits (`50 MB` / `1,000,000` rows / `500` columns `PROPOSED` bounds for `V1`).
4. Platform stores the original file immutably and processes the upload asynchronously.
5. Platform displays processing progress and status transitions.
6. Once processing and validation succeed (`ready`), the user can inspect the schema, paginated preview, and quality summary.

**Important rules:**
- Preserve the original uploaded file immutably; never silently overwrite it (`CONFIRMED`).
- Show understandable validation and processing errors (without raw stack traces).
- Do not make a dataset available for downstream analysis until required processing and validation have completed.

---

### 4.4 Data Cleaning (`Version 2`)

**Purpose:** Help users prepare and fix messy data through a guided visual interface without requiring SQL or Python.

**Essential Version 2 cleaning tools (`CONFIRMED`):**
1. **Handle missing values** (inspect nulls; drop rows/columns or impute with mean/median/mode/constant/forward-fill).
2. **Remove duplicate rows** (exact or subset-of-columns deduplication).
3. **Change column data types** (safe casting with parse-error counts).
4. **Rename columns**.
5. **Remove unwanted columns**.
6. **Filter rows**.
7. **Clean text values** (e.g., trim whitespace, normalize case).

**Planned advanced cleaning operations (`DEFERRED` to later development — preserved in product vision):**
- Outlier detection and handling (IQR/Z-score flagging, filtering, or capping).
- Split columns by delimiter.
- Merge / concatenate columns.

**What users see:**
- Dataset and version selector.
- Data preview and data-quality alerts (null counts, duplicates, type issues).
- Guided operation configuration panel.
- Affected-data summary (row/column deltas, parse errors) and side-by-side **Before vs. After** preview.
- Transformation history and Undo/Redo controls.

**Actions users can perform:**
- Select dataset and version.
- Choose and configure a cleaning operation.
- Preview changes before committing.
- Apply or cancel the operation.
- Inspect transformation history and Undo/Redo versions.

**Step-by-step behaviour:**
1. User selects a dataset and version.
2. Platform displays a data preview and quality summary.
3. User chooses a cleaning operation and configures its parameters.
4. Platform computes an affected-data summary and a before/after preview where practical.
5. User applies or cancels the operation.
6. Applied changes create a new derived dataset version (`v2`, `v3`, ...) while preserving the original upload (`v1`) untouched.
7. User can inspect recorded transformation history and use supported Undo/Redo operations.

**Requirements:**
- Clearly explain what each operation does in beginner-friendly language.
- Show affected columns and records where practical.
- Protect the original upload (`v1`).
- Record transformations and their order (`cleaning_operations`).
- Handle failed operations safely without corrupting the previous valid version.
- Warn users when an operation may remove or alter data (e.g., dropping rows/columns or coercing unparseable values to null).

---

### 4.5 SQL Lab (`Version 2`)

**Purpose:** Let users query authorized project datasets using read-only analytical SQL.

**Interface (what users see):**
- Dataset and table explorer (scoped to authorized project datasets).
- SQL editor (`JetBrains Mono`, syntax highlighting, line numbers).
- Run Query action.
- Query execution status (running, duration, row count, errors).
- Paginated results table.
- Query history tab (`query_runs`).
- Saved queries tab (`saved_queries`).

**Actions users can perform:**
- Write SQL.
- Execute SQL.
- Inspect results.
- Save and reuse named queries.
- Review query history.
- Export permitted results (CSV in `V2`; Excel `.xlsx` in `V4` or `PROPOSED` earlier).

**Step-by-step behaviour:**
1. User selects an authorized project dataset or table from the explorer.
2. User writes a read-only SQL query (e.g., `SELECT`, `WITH` CTEs, `JOIN`, `GROUP BY`, `ORDER BY`, window functions).
3. Platform validates the query using AST inspection and an approved function/statement policy.
4. Query executes inside an isolated DuckDB execution environment (`ADR-004` `PROPOSED` worker/subprocess model).
5. Platform displays bounded, paginated results alongside execution duration and status.
6. User may save the query for reuse, export permitted results, or pass results into downstream visualization.

**Example:**

```sql
SELECT city, COUNT(*) AS customers
FROM customers
GROUP BY city
ORDER BY customers DESC;
```

**Security requirements:**
- Only authorized datasets belonging to the signed-in user may be queried.
- User-provided filesystem paths and arbitrary URLs must never be accepted.
- SQL validation must use AST-based inspection and an approved read-only function/statement policy.
- Enforce execution timeout (`30s` provisional `PROPOSED`), memory (`512 MB` provisional `PROPOSED`), CPU, result-size, and concurrency limits.
- Re-verify ownership on the server when retrieving query results or exports.
- Show beginner-friendly SQL errors without exposing internal paths, credentials, or stack traces.

---

### 4.6 Explore Data (EDA) (`Version 3`)

**Purpose:** Help users understand the structure, quality, and statistical characteristics of their data without needing to write code.

**What users see and tools available:**
- Dataset and version selector.
- Dataset summary (row/column counts, memory/type breakdown, sample size `N`).
- Descriptive statistics (count, missing %, mean, median, mode, std dev, variance, min, quartiles, IQR, skewness).
- Column distributions (histograms, box plots, categorical frequencies).
- Missing-value analysis.
- Duplicate analysis.
- Outlier detection.
- Correlation analysis (Pearson/Spearman matrix and heatmap).
- Automated EDA summary (plain-English highlights and warnings).

**Actions users can perform:**
- Select a dataset or derived version to profile.
- Switch between analysis views and inspect individual columns.
- Save or carry useful findings into **Visualization Studio** or **Reports**.

**Step-by-step behaviour:**
1. User selects a dataset or valid derived version (`ready` state).
2. Platform profiles its columns and records (or loads the computed EDA profile).
3. Platform displays summary metrics, distributions, correlations, anomaly indicators, and the Automated EDA summary.
4. User selects specific columns or analysis tabs to explore further.
5. User can save findings or jump directly to **Visualization Studio** to build custom charts.

**Requirements:**
- Explain statistics in accessible, beginner-friendly language (e.g., plain-English tooltips for IQR or standard deviation).
- Distinguish exact statistics from estimates or bounded samples.
- Clearly identify the dataset version being analyzed.
- Avoid exposing sensitive sample values unnecessarily.
- Explain clearly when an analysis is unavailable or limited (e.g., correlation on non-numeric columns or constant columns).

---

### 4.7 Visualization Studio (`Version 3`)

**Purpose:** Allow users to create, customize, save, and export interactive charts (powered by Plotly) from datasets or supported SQL query results.

**Chart types (`Version 3` — `CONFIRMED`):**
- All nine chart types are in approved Version 3 scope (kept beginner-friendly and developed incrementally): **Bar**, **Line**, **Pie**, **Scatter**, **Histogram**, **Donut**, **Area**, **Box Plot**, and **Heatmap** (see [VISUALIZATION_ENGINE.md](../06-analytics/VISUALIZATION_ENGINE.md)).

**What users see:**
- Data source selector (dataset version or supported SQL query result).
- Chart configuration panel (chart type, X/Y fields, grouping, aggregation, sorting, limit).
- Customization controls (title, axis labels, legend visibility, color palette).
- Live interactive Plotly preview canvas (hover tooltips, zoom/pan, legend toggling).

**Actions users can perform:**
- Choose data source, chart type, fields, and aggregation (`SUM`, `AVG`, `COUNT`, `MIN`, `MAX`).
- Customize titles, labels, legends, and appearance.
- Preview live chart updates (backed by server-side aggregation).
- Save visualization to the project, reopen/edit saved charts, or export chart images (PNG/SVG).

**Step-by-step behaviour:**
1. User chooses a dataset, derived version, or supported SQL result.
2. User chooses a chart type.
3. User selects relevant fields and axes, plus aggregation and grouping when appropriate.
4. User customizes titles, labels, legends, and visual appearance.
5. Platform validates compatibility and displays a live Plotly preview.
6. User saves the visualization definition (`chart_config`) to the project for reuse in Dashboards and Reports.

**Requirements:**
- Recommend suitable chart types where useful.
- Validate field selections and data-type compatibility before rendering.
- Explain invalid chart configurations clearly in plain English.
- Allow saved visualizations to be reopened and edited.
- Preserve the source dataset/version (or query) and configuration used.

---

### 4.8 Dashboards (`Version 4`)

**Purpose:** Combine saved visualizations and key metrics into an interactive, multi-widget analytical view.

**Elements (what users see):**
- Dashboard title and description.
- Interactive dashboard filter bar.
- KPI summary cards.
- Saved charts arranged on a responsive, adjustable grid.
- Edit Layout vs. View Mode controls.

**Actions users can perform:**
- Create, rename, save, reopen, and delete dashboards.
- Add saved visualizations and supported KPI cards.
- Arrange and resize elements on the grid.
- Configure applicable dashboard-level filters.

**Step-by-step behaviour:**
1. User creates a dashboard inside a project.
2. User adds saved visualizations from Visualization Studio and/or KPI cards.
3. User arranges and resizes elements on the layout grid.
4. User configures dashboard filters (e.g., date range or category filter).
5. User saves and reopens the dashboard; changing a filter refreshes compatible widgets with live backend data.

**Requirements:**
- Related dashboard filters must update all applicable visualizations together.
- Filters must respect each visualization's source dataset/version and supported fields.
- Clearly indicate when a widget cannot respond to a selected filter.
- Preserve dashboard layout and configuration in PostgreSQL.
- Show understandable empty, loading, and error states per widget and for the dashboard as a whole.

---

### 4.9 Reports (`Version 4`)

**Purpose:** Turn analytical work into organized, presentable, exportable reports.

**Report sections (what users see/include):**
- Title and project information.
- Executive summary.
- Dataset description (including source dataset and version).
- Key statistics (from EDA).
- Charts and visualizations.
- Findings.
- Conclusions.
- User-authored recommendations.

**Actions users can perform:**
- Create a report inside a project.
- Add text sections, findings, statistics, and saved visualizations.
- Arrange report sections.
- Preview the assembled report.
- Save and export the report (`PDF`, `Excel (.xlsx)`, and `CSV` where appropriate to the content).
- View report generation history and download past exports.

**Step-by-step behaviour:**
1. User creates a report and selects its project context and source dataset version(s).
2. User adds text narrative, EDA statistics, findings, and saved visualizations.
3. User arranges the report sections.
4. User previews the report layout and content.
5. User saves the report and triggers export to PDF, Excel, or CSV.

**Requirements:**
- Preserve report formatting where supported by the chosen export format.
- Identify the source datasets and exact dataset versions included.
- Clearly distinguish user-written conclusions/recommendations from automatically generated statistical findings.
- Never invent recommendations or analytical results.
- Provide clear export failure messages and safe retry options.

---

### 4.10 AI Data Analyst — Later Release (`Version 5` — `DEFERRED`)

**Purpose:** Let users ask questions about authorized datasets in natural language.

**Example:** `"Which product generated the highest revenue?"`

**Expected step-by-step behaviour:**
1. Understand the user's natural-language question.
2. Identify relevant authorized dataset(s) and schema.
3. Generate an appropriate analysis plan or read-only SQL/Python operation.
4. Validate and execute the operation inside sandboxed limits.
5. Display the computed result.
6. Explain the method, assumptions, and inspectable evidence (e.g., generated SQL and source dataset version).
7. Offer a relevant visualization where useful.

**Requirements:**
- Never invent or hallucinate results.
- Always show the source dataset, version, and inspectable evidence.
- Explain assumptions and uncertainty plainly.
- Respect dataset ownership permissions and query execution limits.
- Require appropriate user confirmation before any consequential action.

---

### 4.11 Machine Learning Lab — Later Release (`Version 6` — `DEFERRED`)

**Purpose:** Make common supervised and unsupervised machine-learning workflows accessible through a guided, leakage-safe interface (Scikit-learn).

**Proposed capabilities:**
- Dataset and version selection.
- Target-column selection.
- Regression, Classification, and Clustering tasks.
- Training and test split configuration.
- Asynchronous model training.
- Evaluation metrics and model comparison.
- Feature importance inspection.
- Saved experiment results.

**Requirements:**
- Explain modeling choices and metrics in beginner-friendly language.
- Prevent target leakage and inappropriate evaluation (e.g., warning against training/evaluating on the same split or leaking target-derived columns).
- Show model limitations alongside evaluation metrics.
- Record the exact dataset version and configuration used for every experiment.
- Do not present model predictions as guaranteed outcomes.

---

### 4.12 Data Pipelines — Later Release (`Version 7` — `DEFERRED`)

**Purpose:** Automate repeatable data import and transformation workflows.

**Proposed capabilities:**
- Add data sources supported by the platform.
- Add transformation steps (reusing proven Data Cleaning / SQL steps).
- Connect workflow steps into a directed workflow.
- Configure each step.
- Preview intermediate/final outputs.
- Execute pipelines manually.
- Schedule automated runs.
- View execution history, run status, and error logs.

**Requirements:**
- Clearly show workflow dependencies.
- Validate configurations before execution.
- Provide run status and understandable error diagnostics.
- Keep full execution history.
- Prevent unauthorized access to source data.
- Introduce scheduling and automation only after the required background job infrastructure (`ADR-005`) is ready.

---

## 5. How Features Connect (`CONFIRMED`)

The platform operates as a single connected analytical workspace:

**Projects → Datasets → Data Cleaning / SQL Lab → EDA → Visualization Studio → Dashboards / Reports**

Later, **AI Data Analyst (`V5`)**, **Machine Learning Lab (`V6`)**, and **Data Pipelines (`V7`)** extend this foundation.

Users can:
- Revisit earlier steps at any time without losing work.
- Analyze the same dataset in multiple ways (e.g., SQL Lab and EDA side by side).
- Create multiple visualizations from one dataset version or SQL query.
- Reuse saved SQL queries and saved visualizations across the project.
- Combine saved visualizations into Dashboards and Reports.
- Trace which project, dataset, and dataset version produced any analytical output.

The workflow **never** forces users down a single rigid path.

---

## 6. Data Version and Source Awareness (`CONFIRMED` Lineage / `PROPOSED` Stale-Output Indicators)

Every analytical output must retain sufficient source metadata to identify:
- The **project** (`project_id`).
- The **dataset** (`dataset_id`).
- The **relevant dataset version or snapshot** (`dataset_version_id`).
- The **SQL query or transformation configuration**, where applicable.
- The **timestamp** the result was generated.

### Stale Output Awareness (`PROPOSED`)
- When a source dataset's active version changes (for example, `v2` is created via Data Cleaning or an undo/redo step occurs), the platform must **not** silently imply that older charts, dashboards, or reports reflect the newest version.
- Downstream outputs built on an earlier version should display their source version badge and, where supported, flag that a newer version exists with a clear **Refresh** or **Review** action.

### Original Immutability (`CONFIRMED`)
- The original uploaded file (`v1`) remains immutable in storage.
- Cleaning and processing always create derived snapshots (`v2`, `v3`, ...).

---

## 7. Common User Interface Behaviour (`CONFIRMED` Core States / `PROPOSED` Extended Patterns)

All feature pages follow consistent interaction and visual patterns aligned with the [Design System](../02-design/DESIGN_SYSTEM.md) and [UI/UX Specifications](../02-design/UI_UX_SPECIFICATIONS.md).

**Page layout:**
- Consistent application navigation (collapsible sidebar + `64px` top bar).
- Clear page title and plain-English description.
- Main working area.
- Contextual actions.
- Consistent spacing, typography (`Inter` & `JetBrains Mono`), and component styles.

**Common states across pages:**
1. **Initial empty state** — Explains why the view is empty and offers one clear starting CTA.
2. **Loading and processing** — Skeleton placeholders or progress/status indicators; never freezes silently.
3. **Success** — Clear confirmation feedback paired with real updated data.
4. **Validation warning** — Actionable inline warnings (e.g., missing values, unparseable rows, invalid chart fields).
5. **Recoverable error** — Plain-English explanation without raw stack traces, plus retry/fix guidance.
6. **Permission error** — Clear access-denied message when a resource is unauthorized or unavailable.
7. **No-results state** — Helpful message when search, filters, or a SQL query return zero matching rows.

**Interaction principles:**
- Destructive actions (delete project, delete dataset, delete dashboard, etc.) require an explicit confirmation dialog explaining the impact.
- Long-running work shows progress and job status.
- Users understand what an action will do before applying it (e.g., Data Cleaning before/after preview).
- Important operations provide clear visual feedback.
- Forms validate inputs upfront and explain errors inline.
- Avoid unnecessary modal dialogs and excessive navigation hops.
- Use beginner-friendly wording without hiding advanced analytical capabilities.

---

## 8. Product Design Principles (`CONFIRMED`)

1. Beginner-friendly but capable for professional use.
2. Clean visual design with **Light** theme as the default plus **Dark** and **System** theme options saved in User Settings.
3. Consistent behaviour across all tabs.
4. Avoid unnecessary feature expansion.
5. Keep related work organized in projects.
6. Preserve original data and trace derived results.
7. Protect user data and enforce ownership on the server.
8. Make errors understandable and actionable.
9. Support a responsive layout for desktop, tablet, and mobile.
10. Make advanced functionality available progressively rather than overwhelming new users.

---

## 9. Release Alignment (`CONFIRMED`)

The seven-version incremental release sequence is preserved from [RELEASE_PLAN.md](./RELEASE_PLAN.md):

| Release | Features | Status |
|---|---|---|
| **Version 1** | Authentication, Overview, Projects, Datasets and uploads (plus Public Site & User Settings) | `CONFIRMED` |
| **Version 2** | Data Cleaning and SQL Lab | `CONFIRMED` |
| **Version 3** | Explore Data (EDA) and Visualization Studio | `CONFIRMED` |
| **Version 4** | Dashboards and Reports | `CONFIRMED` |
| **Version 5** | AI Data Analyst | `DEFERRED` |
| **Version 6** | Machine Learning Lab | `DEFERRED` |
| **Version 7** | Data Pipelines | `DEFERRED` |

The release plan intentionally does not establish calendar delivery dates.

---

## 10. Scope Exclusions (`CONFIRMED`)

The initial product is a **single-user personal workspace** (`ADR-006`).

Do **not** introduce any of the following without explicit approval:
- Team and member management.
- Invitations or shared multi-user workspaces.
- Complex collaboration workflows.
- Organization administration dashboards.
- Complex role-based access control (RBAC).
- Pricing, billing, or subscription pages.
- Unapproved external integrations or marketplaces.

Basic personal **User Settings** (Profile, Change Password, Active Sessions management, Account Recovery & Security Notifications, Account Deletion with 30-day recovery period, Account Preferences, Theme Preference, Sign Out) remain in scope (`Version 1`).

---

## 11. Decisions Requiring Further Review (`PENDING` / `PROPOSED`)

The following items are **not** automatically confirmed by this document and require explicit user review and approval before implementation of the affected areas:

1. **Exact Overview layout and widgets** (`PENDING`) — Final arrangement of cards and quick actions for `V1`.
2. **Exact Projects and Datasets page layouts** (`PENDING`) — Card vs. table defaults and action placement.
3. **Detailed screen-by-screen interactions** (`PROPOSED`) — Finalized micro-interactions building on [UI_UX_SPECIFICATIONS.md](../02-design/UI_UX_SPECIFICATIONS.md).
4. **Dark theme color tokens** (`PROPOSED — Pending User Approval`) — Review and approve the proposed Dark-mode palette tokens in [DESIGN_SYSTEM.md](../02-design/DESIGN_SYSTEM.md) for Light/Dark/System theme support.
5. **Dashboard filter behaviour and compatibility rules** (`PENDING`) — Cross-dataset filter mapping and stale-output refresh rules.
6. **Report templates and export fidelity** (`PENDING`) — PDF layout templates and Excel sheet structure.
7. **Detailed AI, ML, and pipeline workflows** (`DEFERRED`) — Provider selection, privacy terms, and execution budgets for `V5–V7`.
8. **Official product name and domain** (`PENDING`) — Currently working name *Analytics Platform*.

---

## 12. Approval Status

The core workflow, strict scope boundaries, and **Decisions 1–7** documented in this file are **`CONFIRMED`**. Individual UI micro-interactions, layout defaults, and future-version specifics retain their section-level `PROPOSED`, `PENDING`, or `DEFERRED` labels until explicitly approved.

- Existing `CONFIRMED` architecture and security decisions remain governed by [SYSTEM_ARCHITECTURE.md](../03-architecture/SYSTEM_ARCHITECTURE.md), [ARCHITECTURE_DECISIONS.md](../03-architecture/ARCHITECTURE_DECISIONS.md), and [SECURITY_REQUIREMENTS.md](../05-security/SECURITY_REQUIREMENTS.md).
- Implementation must follow the approved [Release Plan](./RELEASE_PLAN.md) and the readiness gates in [PROJECT_CONTEXT.md](../09-quality-and-planning/PROJECT_CONTEXT.md).

---

## Related Documents

- [Documentation Index](../README.md)
- [Product Vision](./PRODUCT_VISION.md)
- [Product Requirements (PRD)](./PRODUCT_REQUIREMENTS.md)
- [Feature Catalogue](./FEATURE_CATALOGUE.md)
- [User Journeys](./USER_JOURNEYS.md)
- [Release Plan](./RELEASE_PLAN.md)
- [Information Architecture](../02-design/INFORMATION_ARCHITECTURE.md)
- [UI/UX Specifications](../02-design/UI_UX_SPECIFICATIONS.md)
- [Project Context](../09-quality-and-planning/PROJECT_CONTEXT.md)
