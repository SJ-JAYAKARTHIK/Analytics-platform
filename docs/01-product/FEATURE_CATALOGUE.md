# Feature Catalogue

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Module List & Scope)  

---

## Simple Explanation

The **Feature Catalogue** is the master inventory of every feature in our platform. Each feature has a unique ID (like `APP-DS-01`), belongs to a specific navigation area, and is tagged with the exact release version (`V1` to `V7`) so nothing gets built out of order or sneaks in unapproved.

---

## 1. Public Website Features (`Version 1` — `CONFIRMED`)

| ID | Area | Feature | Status |
|---|---|---|---|
| `PUB-01` | Home | Product introduction, workflow overview, main capabilities, preview, Sign Up CTA | `CONFIRMED` |
| `PUB-02` | Features | Detailed capability breakdown across analytics modules | `CONFIRMED` |
| `PUB-03` | Solutions | Use-case pages for students, analysts, data scientists, and businesses | `CONFIRMED` |
| `PUB-04` | Learning Resources | Tutorials, guides, platform docs, and beginner learning materials | `CONFIRMED` |
| `PUB-05` | Authentication | Sign Up (name, email, password `12+` chars / `>= 128` supported via Supabase Auth + personal workspace; Supabase-managed hashing) | `CONFIRMED` |
| `PUB-06` | Authentication | Sign In (email + password), Sign Out, and Next.js SSR cookie/refresh session management | `CONFIRMED` |
| `PUB-07` | Authentication | Account & Lost-Email Recovery (normal email recovery, trusted authenticated-device recovery; future manual support-assisted recovery `DEFERRED`) | `CONFIRMED` |
| `PUB-08` | Authentication | Email Verification (deferred until email delivery service is configured) | `DEFERRED` |

---

## 2. Main Application Features (Core Platform — Versions 1–4)

### 2.1 Overview (`Version 1`)
| ID | Feature | Description | Status |
|---|---|---|---|
| `APP-OV-01` | Real Metric Counters | Display live user dataset count and project count | `CONFIRMED` |
| `APP-OV-02` | Recently Opened Datasets | Quick resume cards for recently viewed/edited datasets | `CONFIRMED` |
| `APP-OV-03` | Recent Activities | Chronological log of recent user actions across projects | `CONFIRMED` |
| `APP-OV-04` | Quick Access Actions | Shortcuts to New Project, Upload Dataset, SQL Lab, EDA | `CONFIRMED` |
| `APP-OV-05` | Basic Data Quality Summary | High-level readiness & missing-value/error indicator across datasets | `CONFIRMED` |

### 2.2 Projects (`Version 1`)
| ID | Feature | Description | Status |
|---|---|---|---|
| `APP-PR-01` | Create Project | Create project with name, description, and objective | `CONFIRMED` |
| `APP-PR-02` | Rename & Edit Project | Update project name, description, and objective | `CONFIRMED` |
| `APP-PR-03` | Archive & Delete Project | Archive inactive projects or delete with confirmation | `CONFIRMED` |
| `APP-PR-04` | Organize Artifacts | Group datasets, queries, charts, dashboards, and reports under a project | `CONFIRMED` |
| `APP-PR-05` | Project History | View chronological project activity and changes | `CONFIRMED` |

### 2.3 Datasets (`Version 1`)
| ID | Feature | Description | Status |
|---|---|---|---|
| `APP-DS-01` | Multi-Format Upload | Upload CSV, Excel (`.xlsx`), and JSON files with validation (`.xls` `DEFERRED`) | `CONFIRMED` |
| `APP-DS-02` | Paginated Preview | Browse rows and columns smoothly without loading full file into browser | `CONFIRMED` |
| `APP-DS-03` | Schema & Type Detection | Automatically detect column names, types, row/column counts | `CONFIRMED` |
| `APP-DS-04` | Search & Organize | Search datasets by name/format/status and filter within projects | `CONFIRMED` |
| `APP-DS-05` | Original File Preservation | Store raw uploaded files immutably in object storage | `CONFIRMED` |
| `APP-DS-06` | Dataset Versioning | Track original (`v1`) and derived versions (`v2`, `v3`, ...) on modification | `CONFIRMED` |
| `APP-DS-07` | Rename Dataset | Update a dataset's display name cleanly inside its project | `CONFIRMED` |
| `APP-DS-08` | Download Original File | Download the untouched original uploaded file with ownership verification | `CONFIRMED` |
| `APP-DS-09` | Delete Dataset | Permanently delete a dataset and its versions with confirmation modal | `CONFIRMED` |
| `APP-DS-10` | Upload & Processing Status | Display canonical statuses (`uploaded`, `queued`, `processing`, `ready`, `failed`) | `CONFIRMED` |

### 2.4 Data Cleaning (`Version 2` — 7 Essential Operations)
| ID | Feature | Description | Status |
|---|---|---|---|
| `APP-CL-01` | Handle Missing Values | Inspect column nulls; drop rows/columns or impute (mean, median, mode, constant, forward-fill) | `CONFIRMED` |
| `APP-CL-02` | Remove Duplicate Rows | Detect exact or subset-of-columns duplicate rows and deduplicate safely | `CONFIRMED` |
| `APP-CL-03` | Change Column Data Types | Cast columns safely (`string`, `integer`, `float`, `boolean`, `date`, `datetime`) with error counts | `CONFIRMED` |
| `APP-CL-04` | Rename Columns | Rename dataset columns safely with collision checks | `CONFIRMED` |
| `APP-CL-05` | Remove Unwanted Columns | Drop selected unnecessary columns cleanly | `CONFIRMED` |
| `APP-CL-06` | Filter Rows | Keep or remove rows matching beginner-friendly conditions | `CONFIRMED` |
| `APP-CL-07` | Clean Text Values | Trim whitespace, normalize case, and standardize text values | `CONFIRMED` |
| `APP-CL-08` | Before-and-After Preview | Preview row/schema deltas and sample changes before committing | `CONFIRMED` |
| `APP-CL-09` | Undo & Redo | Step backward and forward through cleaning operations/versions | `CONFIRMED` |
| `APP-CL-ADV` | Advanced Cleaning (Future) | Outlier handling (IQR/Z-score), split columns, merge/concatenate columns (planned for later development) | `DEFERRED` |

### 2.5 SQL Lab (`Version 2`)
| ID | Feature | Description | Status |
|---|---|---|---|
| `APP-SQ-01` | SQL Editor | `JetBrains Mono` editor with syntax highlighting and schema browser | `CONFIRMED` |
| `APP-SQ-02` | Read-Only Query Execution | Run analytical SQL via isolated DuckDB over project dataset versions | `CONFIRMED` |
| `APP-SQ-03` | Results Table & Metrics | Paginated query results, execution duration, row count, clear errors | `CONFIRMED` |
| `APP-SQ-04` | Query History | Automatic log of executed queries (`query_runs`) | `CONFIRMED` |
| `APP-SQ-05` | Save & Reopen Queries | Save named SQL scripts inside a project | `CONFIRMED` |
| `APP-SQ-06` | Export Query Results | Download query results as CSV (and `.xlsx` in V4 / `PROPOSED` in V2) | `CONFIRMED` |

### 2.6 Explore Data / EDA (`Version 3`)
| ID | Feature | Description | Status |
|---|---|---|---|
| `APP-ED-01` | Descriptive Statistics | Mean, median, mode, std dev, min, max, quartiles, skewness | `CONFIRMED` |
| `APP-ED-02` | Distribution Analysis | Histograms, box plots, categorical frequency distributions | `CONFIRMED` |
| `APP-ED-03` | Correlation Analysis | Numeric correlation matrix (Pearson/Spearman) and heatmap | `CONFIRMED` |
| `APP-ED-04` | Outlier & Missingness Analysis | Dedicated EDA views for anomalies and null distributions | `CONFIRMED` |
| `APP-ED-05` | Automated EDA Summary | Plain-English findings, warnings, and sample-size disclosures | `CONFIRMED` |

### 2.7 Visualization Studio (`Version 3`)
| ID | Feature | Description | Status |
|---|---|---|---|
| `APP-VZ-01` | Nine Chart Types | Bar, Line, Pie, Scatter, Histogram, Donut, Area, Box Plot, and Heatmap charts powered by Plotly | `CONFIRMED` |
| `APP-VZ-02` | Visual Builder Controls | Column selection, aggregation, grouping, sorting, chart type switching, beginner-friendly chart recommendations | `CONFIRMED` |
| `APP-VZ-03` | Styling Controls | Custom titles, axis labels, legends, and palette selection | `CONFIRMED` |
| `APP-VZ-04` | Interactive Exploration | Hover tooltips, zoom/pan, legend toggling | `CONFIRMED` |
| `APP-VZ-05` | Save & Export Charts | Save chart definitions to project; export PNG/SVG | `CONFIRMED` |

### 2.8 Dashboards (`Version 4`)
| ID | Feature | Description | Status |
|---|---|---|---|
| `APP-DB-01` | Dashboard Builder | Create dashboards and arrange/resize multiple visualizations | `CONFIRMED` |
| `APP-DB-02` | KPI Cards | Summary metric cards with label, formatted value, optional subtitle | `CONFIRMED` |
| `APP-DB-03` | Interactive Filters | Dashboard-level filters updating connected charts dynamically | `CONFIRMED` |
| `APP-DB-04` | Save & Reopen | Persist dashboard layout and widget configs in PostgreSQL | `CONFIRMED` |

### 2.9 Reports (`Version 4`)
| ID | Feature | Description | Status |
|---|---|---|---|
| `APP-RP-01` | Analysis Summary Builder | Compile dataset context, statistics, findings, and charts | `CONFIRMED` |
| `APP-RP-02` | Multi-Format Export | Export reports and tables to PDF, Excel (`.xlsx`), and CSV | `CONFIRMED` |
| `APP-RP-03` | Report History | List generated reports with timestamp and secure download | `CONFIRMED` |

### 2.10 User Settings (`Version 1`)
| ID | Feature | Description | Status |
|---|---|---|---|
| `APP-ST-01` | User Profile | View/update display name and email | `CONFIRMED` |
| `APP-ST-02` | Change Password | Require current-password verification, update password (`12+` min, `>= 128` supported), revoke all other active sessions while preserving current session, and emit security notification | `CONFIRMED` |
| `APP-ST-03` | Account & Theme Preferences | Basic display preferences and theme selection (`Light` default, `Dark`, `System`) saved in User Settings | `CONFIRMED` |
| `APP-ST-04` | Sign Out | End current authenticated session | `CONFIRMED` |
| `APP-ST-05` | Active Sessions Management | View active sessions, revoke an individual session, and sign out all other devices | `CONFIRMED` |
| `APP-ST-06` | Account Deletion & Recovery | Request account deletion with a 30-day recovery period before permanent purge, plus security notifications | `CONFIRMED` |
| `APP-ST-07` | Lost-Email Recovery | Normal email recovery, trusted authenticated-device recovery (`CONFIRMED`), and future manual support-assisted recovery (`DEFERRED`) | `CONFIRMED` |

---

## 3. Future Intelligence Features (`DEFERRED` — Versions 5–7)

| ID | Module | Release | Core Capabilities | Status |
|---|---|---|---|---|
| `FUT-AI-01` | AI Data Analyst | `Version 5` | Natural-language Q&A, SQL/Python generation, plain-English insights, trend/anomaly detection, chart recommendations, explicit evidence display | `DEFERRED` |
| `FUT-ML-01` | Machine Learning Lab | `Version 6` | Regression, classification, clustering, train/test split, algorithm comparison, evaluation metrics, feature importance | `DEFERRED` |
| `FUT-PL-01` | Data Pipelines | `Version 7` | Multi-source import, chained transformation steps, scheduling, execution & error monitoring | `DEFERRED` |

---

## 4. Excluded Features (Out of Scope)

- Pricing / Subscriptions / Billing (`EXCLUDED`)
- Team / Member / Organization Invitations & Role Management (`EXCLUDED`)
- Enterprise Admin Dashboards (`EXCLUDED`)
- Marketplace / Plugins / Social / Gamification (`EXCLUDED`)

---

## Related Documents

- [Product Requirements](./PRODUCT_REQUIREMENTS.md)
- [Release Plan](./RELEASE_PLAN.md)
- [Information Architecture](../02-design/INFORMATION_ARCHITECTURE.md)
- [Acceptance Criteria](../09-quality-and-planning/ACCEPTANCE_CRITERIA.md)
