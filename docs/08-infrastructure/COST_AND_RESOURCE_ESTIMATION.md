# Cost and Resource Estimation

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `PROPOSED` (Sizing Model — Exact Cloud Pricing `PENDING` Provider Selection)  

---

## Simple Explanation

Running servers, databases, file storage, and future AI APIs costs money every month. **Cost and resource estimation** identifies what consumes compute, RAM, and storage as users join, so we can keep early costs very low while setting sensible limits (like file size and query timeouts) that prevent surprise bills.

---

## 1. Primary Cost Drivers

| Component | Early Dev / Prototype | Small Production Launch (`PROPOSED` Sizing) | Key Growth Driver |
|---|---|---|---|
| **Frontend & Gateway (Next.js SSR)** | Local (`$0`) | 1 small container / SSR edge (`512 MB–1 GB RAM`) | Page traffic & SSR gateway |
| **Backend API (FastAPI)** | Local (`$0`) | 1–2 small containers (`1 GB RAM`, `1 vCPU`) | Concurrent API requests |
| **Analytics Worker** | Local (`$0`) | 1–2 medium containers (`2–4 GB RAM`, `2 vCPU`) | Concurrent uploads, DuckDB SQL, Pandas EDA, PDF rendering |
| **Supabase (Auth + PostgreSQL)** | Local / Free tier (`$0`) | Managed Supabase instance (`CONFIRMED` long-term provider; scale compute/storage as needed) | MAUs, metadata rows, query history volume |
| **Redis** | Optional local (`$0`) | Small managed instance (`256–512 MB RAM`) | Job queue throughput |
| **Object Storage (S3/R2)** | Local disk (`$0`) | Pay-per-GB (`$0.015–$0.023 / GB-month`) | Uploaded files + Parquet versions + PDFs |
| **Email Provider / Custom SMTP** | Console / Dev (`$0`) | Transactional email API (`PENDING` selection) | Auth recovery & security notifications |
| **AI Provider (`Version 5` Future)** | None in V1–V4 (`$0`) | Token-based usage + rate/quota caps | AI queries per user |

---

## 2. Built-In Cost Protection Guardrails (`PROPOSED`)

- **No AI Cost in Versions 1–4:** AI Data Analyst is deferred to Version 5; all EDA automated insights in Version 3 are 100% deterministic Python rules (`$0` token cost).
- **Upload & Row Caps (`50 MB` `PROPOSED`):** Prevents single users from consuming gigabytes of worker RAM and storage unexpectedly.
- **Query Result Cache Expiry (`24h`):** Auto-expires temporary SQL export files.
- **Per-User Storage Quota (`PENDING`):** Consider documenting a fair personal storage cap (e.g., `1–2 GB` per free personal workspace) before public cloud launch.

---

## Related Documents

- [Deployment Architecture](./DEPLOYMENT_ARCHITECTURE.md)
- [Scalability Plan](./SCALABILITY_PLAN.md)
- [Data Lifecycle](../04-database-and-data/DATA_LIFECYCLE.md)
