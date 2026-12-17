# Release Plan

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Release Sequence) / `PROPOSED` (Effort Estimates & Milestones)  

---

## Simple Explanation

Instead of trying to build everything at once (which usually causes bugs and unfinished screens), we build the platform in **7 focused versions**. Each version delivers working, tested features that build cleanly on the version before it. Note that **effort sizes** (Small/Medium/Large) are shown rather than fixed calendar dates so timelines stay realistic.

---

## 1. Proposed Release Sequence (`CONFIRMED`)

| Version | Scope | Core User Value Delivered | Status |
|---|---|---|---|
| **Phase 0** | Foundation & Documentation | Complete documentation package, Next.js + FastAPI skeletons, Docker/dev setup, health check | `In Progress` |
| **Version 1** | Public Site, Authentication, Overview, Projects, Datasets & Uploads | Users can sign up, create projects, upload CSV/Excel/JSON files, and preview schema & rows safely | `CONFIRMED` |
| **Version 2** | Data Cleaning & SQL Lab | Users can fix dirty data non-destructively (with versions & undo/redo) and query data with real SQL | `CONFIRMED` |
| **Version 3** | Explore Data (EDA) & Visualization Studio | Users can inspect statistics, distributions, correlations, and build/save/export interactive Plotly charts | `CONFIRMED` |
| **Version 4** | Dashboards & Reports | Users can combine KPIs and charts into filterable dashboards and export PDF/Excel/CSV reports | `CONFIRMED` |
| **Version 5** | AI Data Analyst | Users can ask natural-language questions backed by validated SQL/Python and visible evidence | `DEFERRED` (Future) |
| **Version 6** | Machine Learning Lab | Users can train, split, compare, and evaluate Regression, Classification, and Clustering models | `DEFERRED` (Future) |
| **Version 7** | Data Pipelines | Users can connect multi-step import/clean workflows, schedule runs, and monitor failures | `DEFERRED` (Future) |

---

## 2. Dependency Graph

```mermaid
flowchart TD
    P0["Phase 0: Foundation & Docs"] --> V1["Version 1: Auth, Overview, Projects, Datasets"]
    V1 --> V2["Version 2: Data Cleaning & SQL Lab"]
    V2 --> V3["Version 3: EDA & Visualization Studio"]
    V3 --> V4["Version 4: Dashboards & Reports"]
    V2 --> V5["Version 5: AI Data Analyst (Future)"]
    V3 --> V5
    V2 --> V6["Version 6: Machine Learning Lab (Future)"]
    V3 --> V6
    V2 --> V7["Version 7: Data Pipelines (Future)"]
```

### Why This Order Matters
- **Version 1 before Version 2:** You cannot clean or query datasets until secure authentication, project ownership, immutable file storage, and dataset parsing exist.
- **Version 2 before Version 3:** Real datasets often need type fixes or null cleanup before EDA correlations and charts make sense; SQL Lab also feeds custom query outputs into Visualization Studio.
- **Version 3 before Version 4:** Dashboards assemble saved charts from Visualization Studio, and Reports package statistics from EDA plus charts.
- **Versions 1–4 before Version 5 (AI):** AI Data Analyst depends on the isolated SQL execution guardrails (`SQL Lab`), dataset metadata (`Datasets`), and statistical context (`EDA`).
- **Versions 2–3 before Version 6 (ML):** ML training depends on clean, typed `dataset_versions` and background job execution.
- **Version 2+ before Version 7 (Pipelines):** Pipelines orchestrate already-proven ingestion and cleaning steps.

---

## 3. Milestone Breakdown & Effort Estimates (`PROPOSED`)

> [!NOTE]
> Effort sizes assume a solo developer assisted by an AI coding agent working carefully with review and testing (`S` = few days, `M` = 1–2 weeks, `L` = 2–4 weeks, `XL` = 4+ weeks). Exact delivery dates are intentionally omitted (`CONFIRMED`) until velocity is observed in Version 1.

| Release | Key Milestones | Est. Effort (`PROPOSED`) | Exit Criteria (Minimum Gate) |
|---|---|---|---|
| **Phase 0** | Docs finalized; Next.js (`src/`, Supabase SSR gateway) & FastAPI skeletons; local Supabase / PostgreSQL; lint/test setup | `S` | Frontend & backend boot locally; `/health` returns 200; CI/lint passes; zero secrets committed |
| **Version 1** | Design system shell; Public pages (no Pricing); Supabase Auth + recovery + Active Sessions + 30-day deletion recovery; Overview; Projects CRUD; CSV/XLSX/JSON upload + profiling + preview; User Settings | `L` | User signs up, creates project, uploads CSV/XLSX/JSON, inspects paginated preview; cross-user isolation & token tests pass |
| **Version 2** | Versioned cleaning engine (7 essential operations) + before/after preview + undo/redo; Isolated DuckDB SQL Lab + saved queries + history + CSV export | `L` | Original file unchanged on clean; undo/redo works; read-only SQL enforces timeouts and workspace scope |
| **Version 3** | Descriptive stats, correlations, outlier/missingness EDA + auto summary; Plotly Visualization Studio (all 9 chart types built incrementally + save/export) | `L` | EDA matches Pandas/NumPy reference tests with sample size shown; charts save, reopen, and export PNG/SVG |
| **Version 4** | Dashboard grid builder, KPI cards, interactive filters; PDF, Excel, CSV report generator | `M–L` | Dashboards persist & filter real data; PDF/XLSX/CSV exports accurately reflect active version & filters |
| **Version 5** | AI provider adapter, prompt/SQL validator, NL-to-SQL/Python, evidence drawer | `L` | AI never bypasses auth or executes write SQL; generated SQL inspectable; facts separated from commentary |
| **Version 6** | Scikit-learn training worker, split/leakage checks, regression/classification/clustering, metrics | `XL` | Leakage checks enforced; training runs asynchronously; metrics & feature importance persisted |
| **Version 7** | Pipeline DAG model, source connectors, scheduler, retry & run monitor | `XL` | Scheduled pipelines execute idempotently; failures surface clear logs and retry controls |

---

## 4. Release Readiness Rules (`CONFIRMED`)

A version is **never** declared complete solely because screens render:
1. All automated unit, integration, and authorization isolation tests pass.
2. Empty, loading, success, and error states are verified in the browser.
3. Responsive layout passes at desktop (`1280px+`), tablet (`768px–1023px`), and mobile (`375px–639px`).
4. Documentation and `README.md` reflect any schema or API changes.
5. No future-version features (`V5–V7`) are faked with hardcoded mock data. Navigation sections are introduced gradually as their implementation stage approaches—never create unfinished functional pages or misleading active controls (`CONFIRMED`).

---

## Related Documents

- [Development Roadmap](../09-quality-and-planning/DEVELOPMENT_ROADMAP.md)
- [Acceptance Criteria](../09-quality-and-planning/ACCEPTANCE_CRITERIA.md)
- [Feature Catalogue](./FEATURE_CATALOGUE.md)
- [Risk Register](../09-quality-and-planning/RISK_REGISTER.md)
