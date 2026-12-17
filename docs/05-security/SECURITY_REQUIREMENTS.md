# Security Requirements

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Core Security Boundaries) / `PROPOSED` (Specific Controls & Rate Limits)  

---

## Simple Explanation

Because users upload private spreadsheets and business data to our platform, **security** cannot be bolted on at the end. Every entrance—login forms, file uploads, SQL queries, download links, and API calls—must assume attackers might send malicious files, probe someone else's dataset ID, or try to crash the server.

---

## 1. Threat Model & Core Security Rules (`CONFIRMED`)

| Threat Area | Mitigation Requirement |
|---|---|
| **Credential & Secret Exposure** | Never place DB URLs, `SUPABASE_SERVICE_ROLE_KEY`, Supabase JWT signing secrets, S3 keys, or AI keys in frontend code (`NEXT_PUBLIC_*`) or Git. |
| **Cross-User Data Access (IDOR)** | Every database query and storage lookup scopes strictly by authenticated `current_workspace.id` (`ADR-006`; Supabase RLS & FastAPI auth details `PENDING` / `PROPOSED`). |
| **Password Compromise** | **Supabase Auth** manages password hashing (`CONFIRMED`); require minimum **12 characters**, support **>= 128 characters** without silent truncation, and require **current-password verification** on password changes (`CONFIRMED`). |
| **Session Hijacking / XSS** | **Next.js Supabase SSR** manages secure cookies and session refresh and acts as gateway to **FastAPI**, which verifies Supabase access tokens (`CONFIRMED` via `ADR-002.1`); exact session expiry/refresh, immediate revocation enforcement, and JWT signing-key verification/rotation remain `PENDING` / `PROPOSED`. Strict React text escaping (no `dangerouslySetInnerHTML`) remains mandatory. |
| **CSRF (Cross-Site Request Forgery)** | Verify `Origin` / `Referer` + `SameSite` cookie policy on Next.js SSR gateway mutations (and CSRF token verification where needed `PROPOSED`). |
| **Malicious File Uploads** | Validate file extension, content signature, ZIP decompression bounds (`.xlsx`), XML external entity (XXE) disablement, and randomized storage keys. |
| **SQL Injection & Engine Abuse** | Parameterized SQLAlchemy queries for PostgreSQL; AST-validated read-only `SELECT`/`WITH` + `enable_external_access=false` + timeouts for DuckDB. |
| **Brute-Force & DoS** | Rate limits on auth endpoints, uploads, and SQL execution (`PROPOSED`); upload byte caps & query timeouts. |
| **Formula Injection on Export** | Neutralize cells starting with `=`, `+`, `-`, `@`, `\t`, `\r` when exporting CSV/Excel (`PROPOSED`). |

---

## 2. Transport & HTTP Security Headers (`PROPOSED`)

- **TLS Everywhere:** Enforce HTTPS in staging and production (HSTS enabled).
- **Recommended Response Headers:**
  - `X-Content-Type-Options: nosniff`
  - `X-Frame-Options: DENY` (or `Content-Security-Policy: frame-ancestors 'none'`)
  - `Referrer-Policy: strict-origin-when-cross-origin`
  - `Content-Security-Policy` restricting script/style/connect origins cleanly.
- **CORS:** Allowlist exact `FRONTEND_URL` origin only; never `Access-Control-Allow-Origin: *` with credentials.

---

## 3. Secrets Management (`CONFIRMED`)

- Local development uses `.env` (gitignored) copied from `.env.example`.
- Staging and production inject secrets via cloud secrets manager / runtime environment variables.
- Rotate `SUPABASE_SERVICE_ROLE_KEY`, JWT signing keys (rotation procedure `PENDING` / `PROPOSED`), S3 credentials, and AI API credentials periodically and immediately upon suspected exposure.

---

## 4. Security Verification Requirements

Every release gate requires automated tests verifying:
- Unauthenticated requests to `/api/v1/projects`, `/datasets`, `/queries`, `/dashboards`, `/reports` return `401`.
- Cross-user IDOR attempts return `403`/`404` and leak zero metadata.
- Disallowed SQL statements (`DROP`, `COPY`, `ATTACH`, `read_csv('/etc/passwd')`) are rejected before execution.
- Oversized or malformed `.xlsx` ZIP bombs fail safely without crashing workers.

---

## Related Documents

- [Authentication Design](./AUTHENTICATION_DESIGN.md)
- [Authorization Design](./AUTHORIZATION_DESIGN.md)
- [Data Privacy](./DATA_PRIVACY.md)
- [SQL Engine Design](../04-database-and-data/SQL_ENGINE_DESIGN.md)
- [Testing Strategy](../09-quality-and-planning/TESTING_STRATEGY.md)
