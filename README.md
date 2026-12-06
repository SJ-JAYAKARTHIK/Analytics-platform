# Analytics & AI Platform

A unified, beginner-friendly Data Analytics and AI platform designed to guide users through the full workflow:

**Upload → Understand → Prepare → Analyze → Visualize → Predict → Decide**

This project is being built step by step using a modular monolith architecture:
- **Frontend:** Next.js, React, TypeScript, Tailwind CSS (with Plotly for charts)
- **Backend API:** Python, FastAPI
- **Data & ML Engine:** DuckDB, Pandas, NumPy, Scikit-learn
- **Metadata Database:** PostgreSQL
- **File Storage:** S3-compatible object storage (local storage during early development)

---

## Planning Documents

All project specifications and design plans live in the [`docs/`](./docs) folder:

- [`docs/PRODUCT_REQUIREMENTS.md`](./docs/PRODUCT_REQUIREMENTS.md) — Product vision, modules, MVP scope, and visual design decisions
- [`docs/SYSTEM_ARCHITECTURE.md`](./docs/SYSTEM_ARCHITECTURE.md) — System layers, tech stack, security boundaries, and folder structure
- [`docs/DATABASE_DESIGN.md`](./docs/DATABASE_DESIGN.md) — Core database tables, relationships, and workspace isolation rules
- [`docs/DEVELOPMENT_ROADMAP.md`](./docs/DEVELOPMENT_ROADMAP.md) — Step-by-step build phases (Phase 0 through Phase 12)

---

## Current Status

**Phase 0 — Step A (Complete):**
- Organized planning documents under `docs/`
- Initialized Git repository (`main` branch)
- Added `.gitignore`, `.env.example`, and this `README.md`

*Frontend and backend application code have not been created yet.*

---

## Prerequisites

To develop this project locally, you need:
- **Git**
- **Node.js** & **npm** (for the Next.js frontend)
- **Python** (for the FastAPI backend; Python 3.11+ recommended for data/ML packages)

---

## Security & Privacy Rules

1. **Never commit `.env` files, passwords, or API keys.** Use `.env.example` as a reference template only.
2. **Never commit real private datasets.** `.gitignore` blocks common dataset files (`.csv`, `.xlsx`, `.parquet`, `.duckdb`, etc.) and `uploads/` / `storage/` folders.
3. **Follow the roadmap one step at a time.** Verify each milestone locally before moving on.
