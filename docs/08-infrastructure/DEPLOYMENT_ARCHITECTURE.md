# Deployment Architecture

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (`ADR-002.1` Supabase Auth + Supabase PostgreSQL & Docker Progression) / `PENDING` (Compute/Worker Hosting Provider, S3 Vendor & Email Provider)  

---

## Simple Explanation

**Deployment architecture** explains how our code runs on a developer's native Windows workstation today (using a Python 3.12 virtual environment and Node.js, without local Docker Desktop or WSL2/Ubuntu per owner decision) and how it will run safely on cloud servers later. In staging and production, **Docker**/containerized deployment packages the Next.js frontend/gateway, FastAPI backend, isolated analytics workers, and Redis (when needed) connected to **Supabase Auth + Supabase PostgreSQL**.

---

## 1. Environment Progression

| Environment | Purpose | Storage & Database | Status |
|---|---|---|---|
| **Local Development (Native Windows)** | Fast day-to-day coding on developer machine (Docker Desktop & WSL2/Ubuntu skipped) | Native Python 3.12 `venv` (`backend/.venv` + `uvicorn`), native Node.js (`frontend/`), hosted **Supabase Auth + Supabase PostgreSQL** dev project, local filesystem `./storage`, console/dev mail logger | `CONFIRMED` |
| **Staging** | Pre-release verification with production-like containers & migrations | **Supabase Auth + Supabase PostgreSQL** (`CONFIRMED` provider), private S3-compatible bucket, TLS | `PROPOSED` |
| **Production** | Live user traffic with backups, monitoring, and secret management | **Supabase Auth + Supabase PostgreSQL** (`CONFIRMED` long-term provider), managed S3-compatible Object Storage, Redis, TLS, autoscaled API + independent analytics workers | `PROPOSED` / `PENDING` Compute & S3 Vendor |

---

## 2. Production Logical Topology (`PROPOSED`)

```mermaid
flowchart TD
    U["Users (HTTPS)"] --> EDGE["CDN / Reverse Proxy + TLS Termination"]
    EDGE --> FE["Next.js Frontend & SSR Gateway Container(s)"]
    FE --> SA["Supabase Auth (Managed Auth & Sessions)"]
    FE --> API["FastAPI API Container(s) (Token Verification + AuthZ)"]
    SA --> PG["Supabase PostgreSQL (Auth + App Metadata)"]
    API --> PG
    API --> RED["Managed Redis (Queue + Rate Limits)"]
    API --> S3["Private S3-Compatible Object Storage"]
    RED --> W["Independent Analytics Worker Containers (DuckDB, Pandas, Reports)"]
    W --> S3
    W --> PG
```

---

## 3. Staging & Production Container / CI/CD Strategy (`PROPOSED`)

1. **Cloud & CI/CD Containerized Services (`CONFIRMED` for Staging/Prod; Skipped Locally on Native Windows):**
   - `frontend`: Multi-stage Node.js build (`next build` + standalone runtime).
   - `backend-api`: Python 3.12 slim image running `uvicorn` / `gunicorn`.
   - `backend-worker`: Same backend image entrypoint running Celery/ARQ worker + DuckDB/Pandas/Kaleido (note: stronger OS/container isolation required by Phase 9 `ADR-004` and Phase 14 `DEC-020` runs in approved sandbox/Linux container environments).
2. **Database Migrations:** Run `alembic upgrade head` in a pre-deploy step before rolling out new API/worker containers; never manually edit production tables.
3. **CI/CD Pipeline (`PROPOSED`):**
   - On PR/push: Frontend lint + typecheck + build; Backend Ruff/mypy + pytest (unit, integration, isolation tests); Migration check.
   - Staging deploy before production promotion.

---

## 4. Long-Term Provider Strategy (`CONFIRMED`) & Pending Infrastructure Decisions

- **Long-Term Provider Strategy (`CONFIRMED` via `ADR-002.1`):** Keep **Supabase Auth** and **Supabase PostgreSQL** as the preferred long-term providers. Scale compute, storage, and database capacity as necessary, optimize database performance, and scale analytics workers independently.

| Decision | Status | Options to Evaluate |
|---|---|---|
| Auth & Primary PostgreSQL Provider | `CONFIRMED` | **Supabase Auth + Supabase PostgreSQL** (`ADR-002.1`) |
| App & Worker Compute Hosting Provider | `PENDING` | AWS, GCP, Fly.io, Railway, DigitalOcean, Render |
| Primary deployment region | `PENDING` | Select nearest to initial target users & privacy rules |
| S3-compatible provider | `PENDING` | AWS S3, Cloudflare R2, MinIO (local/staging) |
| Email / Custom SMTP provider | `PENDING` | Resend, Postmark, AWS SES, SMTP |

### 4.1 Environment Configuration & `.env.example` Alignment Note (`PROPOSED`)
> [!NOTE]
> The repository's root `.env.example` currently reflects pre-`ADR-002.1` placeholders (`AUTH_SECRET`, `NEXT_PUBLIC_API_URL`, `REDIS_URL`). During **Implementation Phase 1 / Phase 2** (never before implementation begins), update `.env.example` to match `ADR-002.1` and `ADR-005`:
> - **Supabase & Gateway (`ADR-002.1`):** `NEXT_PUBLIC_SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY`, `SUPABASE_URL`, `SUPABASE_SECRET_KEY` (server-only), `SUPABASE_JWKS_URL` (ES256 JWKS), `BACKEND_INTERNAL_URL` (for Next.js SSR gateway → FastAPI), `DATABASE_URL` (Supabase PostgreSQL).
> - **Storage (`ADR-003`):** `STORAGE_BACKEND` (`local` / `s3`), `LOCAL_STORAGE_PATH`, and S3 credentials when cloud storage is enabled.
> - **Background Queue (`ADR-005`):** Omit active `REDIS_URL` requirement until async queue selection (`Celery` vs. `ARQ`) is approved and introduced.

---

## Related Documents

- [System Architecture](../03-architecture/SYSTEM_ARCHITECTURE.md)
- [Scalability Plan](./SCALABILITY_PLAN.md)
- [Backup and Recovery](./BACKUP_AND_RECOVERY.md)
- [Cost and Resource Estimation](./COST_AND_RESOURCE_ESTIMATION.md)
