# Monitoring, Logging, and Error Handling

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Observability Principles) / `PROPOSED` (Log Schema & Alerts)  

---

## Simple Explanation

When something breaks in production—for example, an Excel upload fails or queries slow down—developers cannot guess what happened. **Monitoring and logging** record structured technical breadcrumbs (without ever saving user passwords or private spreadsheet contents) and send alerts when errors spike or disk/memory runs low.

---

## 1. Structured Logging Standard (`PROPOSED`)

All backend API and worker processes emit **single-line JSON logs** to `stdout`/`stderr` containing:
- `timestamp` (ISO-8601 UTC)
- `level` (`INFO`, `WARNING`, `ERROR`, `CRITICAL`)
- `service` (`api` | `worker`)
- `request_id` / `job_id` (correlation ID propagated across API → Queue → Worker)
- `workspace_id` / `user_id` (UUIDs only—never email or raw data)
- `event` (e.g., `dataset.upload.completed`, `sql.query.timeout`, `auth.login.failed`)
- `duration_ms`, `status_code`

### Strict Log Redaction (`CONFIRMED`)
- **Never log:** passwords, Supabase access/refresh tokens, session cookies, recovery tokens, `SUPABASE_SERVICE_ROLE_KEY`, Supabase JWT secrets, `AI_API_KEY`, raw dataset cell contents, or full query result rows.

---

## 2. Health Checks & Key Metrics (`PROPOSED`)

| Metric / Check | Purpose | Alert Threshold (`PROPOSED`) |
|---|---|---|
| `GET /health/live` | Process liveness | Restart container if consecutive failures |
| `GET /health/ready` | PostgreSQL + Redis + Storage connectivity | Alert immediately if degraded > 1 min |
| **HTTP 5xx Error Rate** | Catch backend regressions | `> 1%` over 5 minutes |
| **API P95 Latency** | Catch slow queries/endpoints | `> 1.5 s` on standard endpoints |
| **Queue Depth & Job Failures** | Spot stuck workers or corrupt pipelines | Queue age `> 5 min` or failure rate `> 10%` |
| **Worker RAM / Disk Usage** | Prevent OOM kills or `/tmp` exhaustion | `> 85%` sustained utilization |
| **Auth Failure Spike** | Detect credential stuffing / brute force | Sudden burst above baseline |

---

## 3. Error Handling Contract

- Unhandled exceptions return generic `500 INTERNAL_ERROR` with `request_id` so the user can report the ID without seeing stack traces.
- Background jobs (`analysis_jobs`) capture bounded safe `error_code` + plain-English `error_message` for UI display while full stack trace goes strictly to private server logs / error tracker (e.g., Sentry `PROPOSED`).

---

## Related Documents

- [Data Privacy](../05-security/DATA_PRIVACY.md)
- [API Design](../03-architecture/API_DESIGN.md)
- [Deployment Architecture](./DEPLOYMENT_ARCHITECTURE.md)
