# Scalability Plan

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `PROPOSED` (Scaling Path Without Premature Complexity)  

---

## Simple Explanation

When only a few people use the platform, one API server and one worker can easily handle everything. As hundreds or thousands of users upload files and run queries simultaneously, **scalability planning** tells us exactly *which* part slows down first—and how to scale that part cleanly without rewriting the entire platform.

---

## 1. Bottleneck Analysis & Scaling Phases

| Scale Tier | Typical Bottleneck | Scaling Action (`PROPOSED`) |
|---|---|---|
| **Stage 1: Early Launch (1–500 active users)** | Single worker blocked by large file or PDF export | Run 1–2 API containers + 1–2 dedicated worker containers; local SSD LRU cache for hot Parquet files |
| **Stage 2: Growth (500–5,000 users)** | Concurrent DuckDB SQL Lab & EDA jobs competing for RAM | Separate **light queue** (quick previews/exports) from **heavy analytics queue** (DuckDB SQL, EDA, future ML); scale worker replicas horizontally |
| **Stage 3: High Concurrency (5,000+ users)** | Supabase PostgreSQL read load & large dataset ingestion | Scale **Supabase PostgreSQL** compute/storage/capacity, connection pooling (Supavisor / `PgBouncer`), query/index optimization, read replicas, direct presigned S3 browser uploads |

---

## 2. Specific Scaling Mechanisms (`CONFIRMED` Strategy / `PROPOSED` Tactics)

1. **Long-Term Supabase Provider & Independent Worker Scaling (`CONFIRMED` via `ADR-002.1`):** Keep **Supabase Auth** and **Supabase PostgreSQL** as the preferred long-term providers. Scale compute, storage, and database capacity as necessary, optimize database performance (indexes, pooling, query tuning), and **scale memory-heavy analytics workers (DuckDB, Pandas, NumPy) independently** from the Next.js gateway and FastAPI web containers.
2. **Direct Presigned S3 Uploads (Post-V1 Growth):** When moving past `50 MB` files, switch from proxying uploads through FastAPI to issuing short-lived presigned S3 PUT URLs after auth/project checks, then triggering `/complete-upload`.
3. **Parquet + Columnar Caching:** Because Parquet files are immutable per `dataset_version`, workers can cache frequently queried Parquet files on fast ephemeral NVMe/SSD with LRU eviction—avoiding repeated S3 downloads on consecutive SQL queries.
4. **Pagination & Query Caps:** Strict preview pagination (`<= 200` rows/page) and SQL row limits (`<= 10,000` interactive rows) ensure frontend memory never grows with dataset size.

---

## Related Documents

- [Deployment Architecture](./DEPLOYMENT_ARCHITECTURE.md)
- [SQL Engine Design](../04-database-and-data/SQL_ENGINE_DESIGN.md)
- [Data Processing](../04-database-and-data/DATA_PROCESSING.md)
