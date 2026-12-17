# UI/UX Specifications

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (UX Standards) / `PROPOSED` (Screen-Level Wireframe Behavior)  

---

## Simple Explanation

**UI/UX specifications** describe what happens on every screen when things go right *and* when things go wrong—what a user sees when they have no data yet, while a large file is still loading, when a SQL query has a typo, or before they delete a project. Defining these states upfront prevents broken or confusing screens.

---

## 1. Universal UI State Standards (`CONFIRMED`)

Every screen and async panel in the application must implement all four states:

| State | Required Visual & Behavioral Pattern |
|---|---|
| **Loading** | Skeleton placeholders matching final card/table dimensions (for initial loads) or inline progress bar/spinner with descriptive text (e.g., `"Profiling 48,200 rows..."`). Never freeze the UI silently. |
| **Empty** | Friendly neutral illustration/icon, clear plain-English explanation of why it's empty, and one primary action button (e.g., `"No datasets yet — Upload CSV, Excel, or JSON"`). |
| **Success** | Immediate confirmation toast or inline banner (`#16865B` + CheckCircle icon) plus updated real data in the view. |
| **Error** | Clear human-readable message (`#D14343` + AlertCircle icon), exact explanation of what failed (without raw stack traces), and a **Retry** or corrective action. |

### Destructive Action Confirmation (`CONFIRMED`)
- Deleting a project, dataset, saved query, visualization, or dashboard **always** opens a confirmation modal naming the item and summarizing what child items will be affected.
- Primary confirm button uses Danger styling (`#D14343`) and sits away from Cancel to avoid accidental clicks.

---

## 2. Screen-by-Screen Behavior Specifications

### 2.1 Public Website (`/`, `/features`, `/solutions`, `/resources`)
- Clean hero section with value proposition and clear `Get Started` / `Sign Up` CTA.
- Product preview section showing honest visual representations of the workflow (no misleading claims of unreleased V5–V7 features as live today).
- Learning Resources organized by category: Getting Started, Data Cleaning Basics, SQL Lab Guide, Understanding EDA.
- **No Pricing link or banner anywhere.**

### 2.2 Authentication (`/auth/sign-in`, `/auth/sign-up`, `/auth/forgot-password`, `/auth/reset-password`)
- Centered card on `#F7F9FC` background.
- Inline field validation on blur/submit (valid email format, minimum **12-character** password requirement and **>= 128-character** passphrase support shown upfront without silent truncation).
- Password visibility toggle with accessible `aria-label`.
- Submit button enters loading state (`Signing in...`) and disables double submission.
- Password & lost-email recovery supports normal email recovery (always showing a neutral confirmation message regardless of whether the email exists) and links/guidance for trusted authenticated-device recovery (while future manual support-assisted recovery remains `DEFERRED`).

### 2.3 Overview (`/app/overview`)
- **Top KPI Row (Real Counts Only):** Total Projects, Total Datasets, Datasets Ready, Recent Activity Count.
- **Quick Actions:** `New Project`, `Upload Dataset`, `Open SQL Lab` (when V2+ active).
- **Recently Opened Datasets:** List with dataset name, format badge, row/column count, version tag (`v2`), and `Open` link.
- **Basic Data Quality Summary:** Shows real count of datasets with warnings (missing values / failed parse) vs. clean/ready.
- **Recent Activities:** Timestamped list of actual actions (upload, clean, query saved, report generated).

### 2.4 Projects (`/app/projects` & `/app/projects/[id]`)
- Card or table grid of projects with name, description snippet, objective tag, dataset count, last updated date.
- Create/Edit modal for Name (required), Description, Objective.
- Filter toggle for `Active` vs `Archived` projects.
- Project Detail page provides tabs for `Datasets`, `Cleaning & Versions`, `Saved Queries`, `Visualizations`, `Dashboards`, `Reports`, and `History`.

### 2.5 Datasets (`/app/datasets` & `/app/datasets/[id]`)
- **Upload Drawer/Modal:** Drag-and-drop zone accepting `.csv`, `.xlsx`, `.json` (`CONFIRMED`; `.xls` `DEFERRED`) with clear file-size limit label (`50 MB` `PROPOSED`), upload progress %, and friendly status badges mapping directly to canonical dataset statuses (`uploaded`, `queued`, `processing`, `ready`, `failed`) and job statuses (`queued`, `running`, `succeeded`, `failed`, `cancelled`).
- **Dataset List & Actions:** Search/filter datasets, **Rename Dataset**, **Download Original File**, and **Delete Dataset** (with confirmation modal).
- **Dataset Detail View:**
  - Header with Dataset Name (with rename action), Format badge, Version selector dropdown (`v1 (Original)`, `v2`, ...), Row & Column count, and **Download Original** button.
  - **Schema Tab:** Table of columns showing Name, Detected Type badge, Missing Count & %, Sample Values.
  - **Data Preview Tab:** Paginated table (`25 / 50 / 100` rows per page), column horizontal scroll, sticky header, `tabular-nums`, explicit null indicator (`null` in muted italic `#94A3B8` so blanks aren't confused with empty strings).

### 2.6 Data Cleaning (`/app/cleaning`) — `Version 2`
- Left/Top bar: Select Dataset & Base Version (`v1`).
- **Quality Alerts Panel:** Lists detected issues (columns with nulls, duplicate row count, mixed/string-encoded numbers or dates).
- **Operation Builder:** Guided forms for the seven essential Version 2 operations: **Handle Missing Values**, **Remove Duplicate Rows**, **Change Column Data Types**, **Rename Columns**, **Remove Unwanted Columns**, **Filter Rows**, and **Clean Text Values** (advanced operations such as outlier handling and split/merge columns remain planned for later releases).
- **Before-and-After Preview Pane:** Split or diff view showing affected row count, schema changes, and sample before/after values *before* committing.
- **Action History & Controls:** `Preview`, `Apply (Create New Version)`, `Undo`, `Redo`, `Reset Draft`.

### 2.7 SQL Lab (`/app/sql-lab`) — `Version 2`
- **3-Zone Workspace:**
  1. Left panel (`260px`): Project selector + Dataset/Table & Column schema explorer (click column name to insert into editor).
  2. Top-right editor: `JetBrains Mono` SQL editor with syntax highlighting, `Run Query` (`Ctrl/Cmd + Enter`), `Save Query`, `Format`, and active row limit/timeout indicator.
  3. Bottom-right output: Tabs for `Results` (paginated table + duration + row count + `Export CSV`), `Query History`, and `Saved Queries`.
- Beginner-friendly SQL error callouts (e.g., pointing out unknown column names or disallowed write statements like `DROP`/`DELETE`).

### 2.8 Explore Data / EDA (`/app/eda`) — `Version 3`
- **Dataset Version Selector** + **Automated EDA Summary Card** at the top highlighting plain-English takeaways, sample size (`N`), and missing-data warning.
- **Tabs:** `Summary Statistics`, `Distributions`, `Correlations`, `Outliers & Missingness`.
- Numeric stats table (`mean`, `median`, `mode`, `std`, `min`, `Q1`, `Q3`, `max`, `missing %`) with brief hover tooltips explaining terms like *Standard Deviation* or *IQR* for students/beginners.

### 2.9 Visualization Studio (`/app/visualizations`) — `Version 3`
- **2-Column Studio:**
  - Left configuration panel (`320px`): Data source (dataset version or saved query), beginner-friendly Chart Type selector covering all nine Version 3 types (**Bar**, **Line**, **Pie**, **Scatter**, **Histogram**, **Donut**, **Area**, **Box Plot**, **Heatmap**) with plain-English use-case hints and non-intrusive `"Recommended"` badges based on selected column types (guiding the user without overriding their manual selection), X/Y/Group/Aggregation selectors, Title/Labels/Palette controls.
  - Right live canvas: Interactive Plotly preview, `Save Visualization`, `Export PNG`, `Export SVG`.

### 2.10 Dashboards (`/app/dashboards`) — `Version 4`
- Top filter bar (global dashboard filters) + `Edit Layout` / `View Mode` toggle + `Add KPI Card` + `Add Saved Chart`.
- Responsive grid where widgets can be dragged/resized cleanly in Edit mode.

### 2.11 Reports (`/app/reports`) — `Version 4`
- Report builder selecting project, dataset version, optional EDA summary, and saved charts.
- Export buttons for **PDF**, **Excel (`.xlsx`)**, and **CSV**.
- History table of previously generated reports with status and download action.

### 2.12 User Settings (`/app/settings`) — `Version 1`
- Clean single-column settings cards:
  - **Profile Info** (display name, email).
  - **Security — Change Password** (requires current-password verification, enforces `12+` char min and `>= 128` char support, preserves current session via safe refresh/rotation while revoking all other active sessions, applies rate limiting, and triggers security notification).
  - **Security — Active Sessions** (lists active sessions showing device type, browser, approximate location only when reliably available, last active time, and current session indicator; allows revoking an individual session or signing out all other devices; emits appropriate security notifications).
  - **Security — Account Recovery & Notifications** (normal email recovery, trusted authenticated-device secure email change after additional identity verification notifying both old and new emails where possible, and security notification visibility; never recovers an account based only on username or email).
  - **Account Preferences** (rows per page, date format).
  - **Theme Preference** (**Light** [default], **Dark**, **System**).
  - **Account Deletion & Sign Out** (requires identity verification and explicit destructive confirmation modal explaining the **30-day recovery period** before permanent purge; disables account access immediately, revokes sessions, permits cancellation during 30 days, and sends notifications on request and after deletion completes; plus Sign Out).

---

## Related Documents

- [Design System](./DESIGN_SYSTEM.md)
- [Responsive Design](./RESPONSIVE_DESIGN.md)
- [User Journeys](../01-product/USER_JOURNEYS.md)
- [Acceptance Criteria](../09-quality-and-planning/ACCEPTANCE_CRITERIA.md)
