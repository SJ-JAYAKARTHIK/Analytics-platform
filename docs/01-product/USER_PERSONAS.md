# User Personas

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Target Audience Segments)  

---

## Simple Explanation

**User personas** are realistic profiles of the people who will use our platform. Thinking about real people—like a university student doing a class project or a business analyst cleaning a messy sales spreadsheet—helps us avoid adding confusing technical jargon or unnecessary features.

---

## 1. Persona Overview

| Persona | Primary Role | Technical Comfort | Key Workflow Focus |
|---|---|---|---|
| **Aarav** | University Student | Beginner | Upload → Understand → Clean → Basic SQL → Charts & Report |
| **Maya** | Business / Data Analyst | Intermediate | Upload → Clean → SQL Lab → Dashboards → Excel/PDF Reports |
| **Devon** | Data Scientist | Intermediate–Advanced | EDA → Distributions/Correlations → Cleaning → ML Lab (V6) |
| **Priya** | Operations / Business Professional | Beginner–Intermediate | Upload → Automated EDA → KPI Dashboards → Export Reports |

---

## 2. Detailed Personas

### Persona 1: Aarav — The Data Analytics Student
- **Background:** Undergraduate student studying economics, business, or computer science; learning SQL, statistics, and data visualization for coursework and portfolio projects.
- **Technical Comfort:** Knows basic Excel; learning SQL and Python; intimidated by terminal setups, PostgreSQL installation, and Docker.
- **Goals:**
  - Upload a Kaggle or class CSV dataset and inspect what columns and missing values exist.
  - Practice writing SQL queries without setting up a local database server.
  - Understand descriptive statistics (mean vs. median, standard deviation, outliers) with clear visual explanations.
  - Export clean charts and a PDF summary for assignments.
- **Pain Points:**
  - Accidentally overwriting raw CSV files in Excel.
  - Cryptic error messages in database tools.
  - Complex enterprise BI interfaces with dozens of admin menus.
- **How Analytics Platform Helps:** Learning Resources on the public site, plain-English UI labels, non-destructive dataset versioning, interactive SQL Lab with helpful error messages, and guided EDA summaries.

---

### Persona 2: Maya — The Data / Business Analyst
- **Background:** Works at a mid-sized company analyzing sales, customer churn, or operations spreadsheets every week.
- **Technical Comfort:** Strong in Excel and SQL; familiar with BI dashboards; wants faster preparation and repeatable workflows.
- **Goals:**
  - Organize datasets and queries cleanly by project.
  - Fix inconsistent dates, duplicate rows, and missing values with a clear before-and-after preview.
  - Join multiple project tables in SQL Lab and save reusable queries.
  - Build KPI dashboards with interactive filters and export clean Excel/PDF reports for stakeholders.
- **Pain Points:**
  - Repeating manual Excel cleanup every time a dataset updates.
  - Spreadsheet freezes when opening 200,000+ row CSVs.
  - Switching between separate tools for cleaning, SQL, and charting.
- **How Analytics Platform Helps:** Server-side paginated previews, undo/redo cleaning operations with version history, DuckDB-powered SQL Lab, Plotly Visualization Studio, and multi-widget Dashboards + Reports.

---

### Persona 3: Devon — The Data Scientist
- **Background:** Practitioner who explores unfamiliar datasets, checks statistical assumptions, and builds predictive models.
- **Technical Comfort:** High in Python, statistics, and ML concepts; values reproducibility and transparency above flashiness.
- **Goals:**
  - Rapidly inspect distributions, skewness, correlations, and outliers across dozens of columns.
  - Trace exact transformations applied between raw dataset `v1` and cleaned dataset `v3`.
  - In future Version 6 (ML Lab), run baseline regression, classification, or clustering experiments with proper train/test splits and leakage warnings.
- **Pain Points:**
  - Tools that hide sample size, drop nulls silently, or show AI guesses as hard facts.
  - No lineage between cleaned data and downstream charts/models.
- **How Analytics Platform Helps:** Explicit sample-size and missing-data reporting in EDA, immutable original files, traceable dataset versions, and transparent model/AI evidence in Versions 5–6.

---

### Persona 4: Priya — The Business Professional Working with Data
- **Background:** Operations manager, marketer, or product lead who regularly receives CSV/JSON/Excel exports from tools and needs answers fast.
- **Technical Comfort:** Comfortable with spreadsheets and web apps; little to no SQL or coding experience.
- **Goals:**
  - Upload a file and immediately get an understandable data quality check and automated EDA summary.
  - Build bar, line, and pie charts without writing code.
  - Ask plain-English questions about trends (in future Version 5 AI Data Analyst) and export polished PDF reports.
- **Pain Points:**
  - Requiring an engineer just to filter, chart, or summarize a dataset.
  - Cluttered UIs filled with developer jargon.
- **How Analytics Platform Helps:** Clean light-first interface, guided Visualization Studio, Automated EDA summaries, KPI dashboards, and one-click PDF/Excel/CSV reporting.

---

## 3. Personas Explicitly Out of Scope (Versions 1–4)

- **Enterprise IT / Workspace Administrators** managing SSO/SAML, billing seats, or organization-wide permission matrices (excluded by [Strict Scope Restrictions](./PRODUCT_VISION.md#4-strict-scope-boundaries-confirmed)).
- **Data Platform Infrastructure Engineers** managing multi-cluster Spark/Kubernetes pipelines inside the UI.

---

## Related Documents

- [Product Vision](./PRODUCT_VISION.md)
- [User Journeys](./USER_JOURNEYS.md)
- [UI/UX Specifications](../02-design/UI_UX_SPECIFICATIONS.md)
