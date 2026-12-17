# Development Roadmap

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Development Environment:** Google Antigravity  
**Status:** `CONFIRMED` (Working Principles & Version 1–7 Progression)  
**Consolidated From:** Root `docs/DEVELOPMENT_ROADMAP.md` (updated to align with the confirmed Version 1–7 Release Plan and strict single-user initial scope)

> [!NOTE]
> For detailed, phase-by-phase execution instructions across **Phases 1–17**, see the master implementation guide: [Implementation Phases](./IMPLEMENTATION_PHASES.md) and track live status in [Implementation Progress](./IMPLEMENTATION_PROGRESS.md).

---

## Simple Explanation

Building an entire analytics platform in one giant step leads to tangled bugs and half-working pages. This **Development Roadmap** defines our step-by-step rules: build one small verified checkpoint at a time, test every module thoroughly, commit clean milestones to Git, and only move forward once the current version actually works.

---

## 1. Working Principles (`CONFIRMED`)

- **Modular monolith first:** Keep code organized cleanly by domain; avoid premature microservices.
- **Small, inspectable changes:** Review plans and file lists before broad edits; never accept giant unverified rewrites.
- **Never commit secrets or real datasets:** Use `.env.example` templates and synthetic test data only.
- **Four UI states everywhere:** Every feature must handle loading, empty, success, and error states.
- **Reproducible analytics:** Preserve original uploaded datasets immutably and track derived versions.
- **Genuine functionality & gradual navigation (`CONFIRMED`):** Future features remain documented in the product scope and roadmap; introduce navigation sections gradually as each implementation stage approaches, and never create unfinished functional pages or misleading active controls (`V5–V7` or unbuilt `V2–V4` tabs).
- **Keep documentation current:** Update relevant `docs/` files whenever architecture or schema decisions evolve.
- **Commit at clean checkpoints:** Verify lint, tests, and local execution before committing.

---

## 2. Release Roadmap Summary

*(See [Release Plan](../01-product/RELEASE_PLAN.md) for detailed dependencies, effort bands, and milestones.)*

| Stage | Scope | Key Exit Criteria |
|---|---|---|
| **Phase 0 — Foundation** | Complete documentation package; Next.js (`src/`, Supabase SSR gateway) + FastAPI skeletons; local Supabase/PostgreSQL; lint & health check | Frontend & backend boot locally; `/health/live` returns 200; no secrets committed |
| **Version 1 — Core Foundation** | Design system shell, Public Website (no Pricing), Supabase Auth (`12+`/`>= 128` chars, recovery, Active Sessions, 30-day deletion recovery, security notifications), Overview, Projects, Datasets & CSV/XLSX/JSON upload + preview, User Settings | End-to-end upload → profile → paginated preview works; cross-user isolation & token verification tests pass |
| **Version 2 — Prepare & Query** | Data Cleaning Engine (7 essential operations: missing values, duplicates, type cast, rename columns, remove columns, filter rows, clean text; plus preview & undo/redo) + SQL Lab (isolated DuckDB, history, saved queries, CSV export) | Originals remain immutable; undo/redo verified; read-only SQL timeouts & isolation verified |
| **Version 3 — Analyze & Visualize** | Explore Data / EDA (stats, distributions, correlations, outliers, auto summary) + Visualization Studio (Plotly Bar, Line, Pie, Scatter, Histogram, Donut, Area, Box Plot, Heatmap + save/export) | EDA stats match reference calculations with sample size shown; charts save & export cleanly |
| **Version 4 — Dashboards & Reports** | Dashboards (grid builder, KPI cards, interactive filters) + Reports (PDF, Excel, CSV exports + secure download history) | Dashboards persist & filter real data; exports match selected data & filters securely |
| **Version 5 — AI Data Analyst** *(Future)* | AI provider adapter, NL-to-SQL/Python, schema-grounded insights, evidence panel | Read-only SQL & safety checks enforced; facts separated from interpretation |
| **Version 6 — Machine Learning Lab** *(Future)* | Regression, classification, clustering, train/test split, leakage prevention, metrics & feature importance | Leakage checks enforced; training runs as background jobs |
| **Version 7 — Data Pipelines** *(Future)* | Multi-source import, chained transformations, cron scheduling, run & error monitoring | Scheduled jobs execute idempotently with clear failure logs & retries |

---

## 3. Recommended Development Workflow per Task (`CONFIRMED`)

When working through each milestone with Google Antigravity:
1. **State the outcome and acceptance criteria** (referencing [Acceptance Criteria](./ACCEPTANCE_CRITERIA.md)).
2. **Inspect existing code and docs first** before editing.
3. **Review a short plan** listing files to create or update.
4. **Implement the smallest useful vertical slice** (schema → backend endpoint/service → frontend UI).
5. **Run linters, type checks, and automated tests** ([Testing Strategy](./TESTING_STRATEGY.md)).
6. **Verify visually in the browser** across desktop, tablet, and mobile widths.
7. **Fix issues immediately** before starting the next feature.
8. **Commit the verified checkpoint** with descriptive Conventional Commits (`chore:`, `docs:`, `feat:`, `fix:`, `test:`).

---

## 4. Definition of Done (`CONFIRMED`)

A feature is complete **only** when:
- [ ] The user can perform the real end-to-end action against PostgreSQL / Object Storage / Engines.
- [ ] Server-side validation and workspace ownership authorization are enforced.
- [ ] Loading, empty, success, and error states are implemented and accessible.
- [ ] Automated unit, integration, and authorization tests pass.
- [ ] Responsive layout works cleanly at desktop, tablet, and mobile widths.
- [ ] Relevant documentation and `README.md` are updated.
- [ ] Zero secrets or private datasets exist in Git.

---

## Related Documents

- [Release Plan](../01-product/RELEASE_PLAN.md)
- [Implementation Phases](./IMPLEMENTATION_PHASES.md)
- [Implementation Progress](./IMPLEMENTATION_PROGRESS.md)
- [Acceptance Criteria](./ACCEPTANCE_CRITERIA.md)
- [Testing Strategy](./TESTING_STRATEGY.md)
- [Project Context](./PROJECT_CONTEXT.md)
