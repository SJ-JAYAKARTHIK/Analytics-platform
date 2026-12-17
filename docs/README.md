# Analytics Platform — Technical Documentation Index

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Stage:** Product Planning and System Design  
**Status Legend:**  
- `APPROVED` / `CONFIRMED` — Explicitly approved or established project decision  
- `PROPOSED` — Recommended design pending final owner approval  
- `PENDING` — Open question requiring clarification before implementation  
- `DEFERRED` — Intentionally postponed to a later release  

---

## Simple Explanation

Think of this `docs/` folder as the **architectural blueprint and instruction manual** for building the Analytics Platform. Before writing code, builders design the rooms, plumbing, electrical wiring, and safety locks on paper so everything fits together cleanly. Every folder below covers one part of the blueprint—what the product does, how it looks, how the software talks, how data is stored safely, and how we test that everything works.

---

## Documentation Map

### 1. Product Strategy & Scope (`01-product/`)
- [Product Vision](./01-product/PRODUCT_VISION.md) — Long-term mission, core workflow, guiding principles, and strict scope boundaries
- [Product Requirements (PRD)](./01-product/PRODUCT_REQUIREMENTS.md) — Functional and non-functional requirements across public site, main app, and future modules
- [User Personas](./01-product/USER_PERSONAS.md) — Target user profiles, skill levels, goals, and pain points
- [Feature Catalogue](./01-product/FEATURE_CATALOGUE.md) — Complete, authoritative feature inventory mapped to release versions
- [User Journeys](./01-product/USER_JOURNEYS.md) — End-to-end user flows from sign-up through upload, cleaning, SQL, EDA, charts, dashboards, and reports
- [Platform Workflows & Feature Behaviour](./01-product/PLATFORM_WORKFLOWS_AND_FEATURE_BEHAVIOUR.md) — (`PROPOSED`) Navigation behaviour, per-tab capabilities, cross-feature connections, version awareness, and common UI states
- [Release Plan](./01-product/RELEASE_PLAN.md) — Version 1 through Version 7 sequence, dependencies, and effort estimates

### 2. UI/UX & Design System (`02-design/`)
- [Design System](./02-design/DESIGN_SYSTEM.md) — Confirmed color palette, typography, spacing, layout dimensions, and component tokens
- [Information Architecture](./02-design/INFORMATION_ARCHITECTURE.md) — Public site map, application navigation structure, and URL routing map
- [UI/UX Specifications](./02-design/UI_UX_SPECIFICATIONS.md) — Screen-by-screen interaction rules, empty/loading/error/success states, and accessibility
- [Responsive Design](./02-design/RESPONSIVE_DESIGN.md) — Breakpoints, sidebar collapse behavior, table/chart adaptation for desktop, tablet, and mobile

### 3. System & Software Architecture (`03-architecture/`)
- [System Architecture](./03-architecture/SYSTEM_ARCHITECTURE.md) — Modular monolith overview, confirmed technology stack, boundaries, and data flows
- [Frontend Architecture](./03-architecture/FRONTEND_ARCHITECTURE.md) — Next.js App Router, `src/` directory layout, Supabase SSR gateway, state management, API client, and Plotly integration
- [Backend Architecture](./03-architecture/BACKEND_ARCHITECTURE.md) — FastAPI domain modules, Supabase token verification, service/repository separation, validation, and worker boundaries
- [API Design](./03-architecture/API_DESIGN.md) — REST conventions, error envelope, pagination, Next.js gateway / Bearer token auth, and endpoint contracts
- [Architecture Decisions (ADRs)](./03-architecture/ARCHITECTURE_DECISIONS.md) — Formal Architecture Decision Records with options, trade-offs, and statuses

### 4. Database & Data Engineering (`04-database-and-data/`)
- [Database Design](./04-database-and-data/DATABASE_DESIGN.md) — Supabase PostgreSQL schema, Mermaid ER diagram, columns, keys, indexes, constraints, and rules
- [Data Ingestion](./04-database-and-data/DATA_INGESTION.md) — CSV, Excel, and JSON upload pipeline, validation, streaming, and malware/bomb guards
- [Data Processing](./04-database-and-data/DATA_PROCESSING.md) — Pandas/NumPy profiling, background job execution, memory caps, and analytical formats
- [Data Versioning](./04-database-and-data/DATA_VERSIONING.md) — Original file immutability, derived version lineage, undo/redo support, and diffs
- [SQL Engine Design](./04-database-and-data/SQL_ENGINE_DESIGN.md) — DuckDB isolated execution model, concurrency evaluation, AST/statement validation, and resource limits
- [Data Lifecycle](./04-database-and-data/DATA_LIFECYCLE.md) — Ingestion, active use, archival, deletion, temporary artifact expiry, and retention policies

### 5. Security & Privacy (`05-security/`)
- [Security Requirements](./05-security/SECURITY_REQUIREMENTS.md) — Threat model, OWASP controls, secrets hygiene, upload safety, and security verification
- [Authentication Design](./05-security/AUTHENTICATION_DESIGN.md) — `ADR-002.1` Supabase Auth, Next.js SSR gateway, FastAPI token verification, password/session/recovery policies, and Active Sessions management
- [Authorization Design](./05-security/AUTHORIZATION_DESIGN.md) — Personal workspace ownership checks, IDOR prevention, and request-level enforcement
- [Data Privacy](./05-security/DATA_PRIVACY.md) — Handling user-uploaded datasets, PII awareness, logging redaction, and user deletion rights

### 6. Core Analytics Engines (`06-analytics/`)
- [EDA Engine](./06-analytics/EDA_ENGINE.md) — Descriptive statistics, distributions, correlations, outlier detection, and automated summaries
- [Data Cleaning Engine](./06-analytics/DATA_CLEANING_ENGINE.md) — Version 2 seven essential operations (missing values, duplicates, type casting, column rename/removal, row filtering, text cleaning), before/after preview, undo/redo, and planned advanced cleaning
- [Visualization Engine](./06-analytics/VISUALIZATION_ENGINE.md) — Plotly chart builder (9 chart types: bar, line, pie, scatter, histogram, donut, area, box plot, heatmap), customization, saving, and export
- [Dashboard Design](./06-analytics/DASHBOARD_DESIGN.md) — Multi-widget grid layout, KPI cards, interactive filters, persistence, and rendering
- [Reporting Design](./06-analytics/REPORTING_DESIGN.md) — Analysis summary generation and PDF, Excel, and CSV export architecture

### 7. Future Intelligence Modules (`07-future-intelligence/`)
- [AI Analyst Architecture](./07-future-intelligence/AI_ANALYST_ARCHITECTURE.md) — Version 5 provider adapter, schema-grounded NL-to-SQL/Python, and evidence presentation
- [AI Safety and Validation](./07-future-intelligence/AI_SAFETY_AND_VALIDATION.md) — Prompt injection defense, SQL allowlisting, sandboxed execution, and hallucination guards
- [Machine Learning Architecture](./07-future-intelligence/MACHINE_LEARNING_ARCHITECTURE.md) — Version 6 Scikit-learn workflows, leakage prevention, evaluation, and model artifacts
- [Data Pipeline Architecture](./07-future-intelligence/DATA_PIPELINE_ARCHITECTURE.md) — Version 7 DAG workflows, scheduling, retries, and run monitoring

### 8. Infrastructure & Operations (`08-infrastructure/`)
- [Deployment Architecture](./08-infrastructure/DEPLOYMENT_ARCHITECTURE.md) — Local dev, Docker containers, staging, and cloud deployment topology
- [Scalability Plan](./08-infrastructure/SCALABILITY_PLAN.md) — Bottleneck analysis, worker scaling, storage tiering, and query concurrency growth
- [Monitoring and Logging](./08-infrastructure/MONITORING_AND_LOGGING.md) — Structured logging, correlation IDs, health checks, metrics, and alert thresholds
- [Backup and Recovery](./08-infrastructure/BACKUP_AND_RECOVERY.md) — PostgreSQL backups, object storage durability, RPO/RTO targets, and restore drills
- [Cost and Resource Estimation](./08-infrastructure/COST_AND_RESOURCE_ESTIMATION.md) — Compute, database, storage, and AI cost drivers with early-stage sizing

### 9. Quality & Project Planning (`09-quality-and-planning/`)
- [Testing Strategy](./09-quality-and-planning/TESTING_STRATEGY.md) — Unit, integration, security/isolation, performance, and end-to-end testing pyramid
- [Acceptance Criteria](./09-quality-and-planning/ACCEPTANCE_CRITERIA.md) — Measurable pass/fail verification criteria per module across Versions 1–7
- [Risk Register](./09-quality-and-planning/RISK_REGISTER.md) — Technical, security, product, and operational risks with mitigations
- [Development Roadmap](./09-quality-and-planning/DEVELOPMENT_ROADMAP.md) — Working principles, release summary, and developer workflow
- [Implementation Phases (Master Guide)](./09-quality-and-planning/IMPLEMENTATION_PHASES.md) — Self-contained 17-phase implementation instructions, contracts, and stop gates (Versions 1–7)
- [Implementation Progress](./09-quality-and-planning/IMPLEMENTATION_PROGRESS.md) — Live phase status, blockers, and test verification tracker
- [Project Context](./09-quality-and-planning/PROJECT_CONTEXT.md) — Single-page onboarding summary, consolidated decision register, and open approvals checklist

---

## Recommended Reading Order Before Coding

1. [Project Context](./09-quality-and-planning/PROJECT_CONTEXT.md) — Get oriented and review decisions awaiting approval.
2. [Product Requirements](./01-product/PRODUCT_REQUIREMENTS.md) & [Feature Catalogue](./01-product/FEATURE_CATALOGUE.md) — Confirm exact scope and release boundaries.
3. [System Architecture](./03-architecture/SYSTEM_ARCHITECTURE.md) & [Architecture Decisions](./03-architecture/ARCHITECTURE_DECISIONS.md) — Understand stack choices and trade-offs.
4. [Database Design](./04-database-and-data/DATABASE_DESIGN.md) & [Security Requirements](./05-security/SECURITY_REQUIREMENTS.md) — Review data model and isolation guarantees.
5. [Design System](./02-design/DESIGN_SYSTEM.md) & [Release Plan](./01-product/RELEASE_PLAN.md) — Prepare for Version 1 execution.
6. [Implementation Phases](./09-quality-and-planning/IMPLEMENTATION_PHASES.md) & [Implementation Progress](./09-quality-and-planning/IMPLEMENTATION_PROGRESS.md) — Execute one approved phase at a time (`"Start Implementation Phase 1."`).
