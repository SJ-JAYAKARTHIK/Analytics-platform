# API Design

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `PROPOSED` (REST Conventions & Endpoint Contracts)  

---

## Simple Explanation

An **API (Application Programming Interface)** is the agreed set of URLs and JSON message formats that let the Next.js frontend and the FastAPI backend talk reliably. Writing down the exact endpoints, inputs, outputs, and error shapes beforehand prevents mismatches between frontend and backend code.

---

## 1. API Conventions (`PROPOSED`)

- **Base Prefix:** `/api/v1` (accessed by the browser through the **Next.js SSR gateway** per `ADR-002.1`).
- **Format:** `application/json` (except `multipart/form-data` for dataset file uploads and binary/stream downloads for exports).
- **Authentication (`CONFIRMED` Architecture / `PENDING` & `PROPOSED` Token Specs):** Browser uses Next.js Supabase SSR secure cookies and session refresh; **Next.js acts as the gateway to FastAPI** and forwards the Supabase access token (`Authorization: Bearer <supabase_access_token>`), which **FastAPI verifies** and pairs with application-level ownership checks (`ADR-006`). Exact session expiry/refresh settings, immediate revocation enforcement, JWT signing-key verification/rotation, and Supabase RLS/FastAPI authorization details remain `PENDING` / `PROPOSED` (see [Authentication Design](../05-security/AUTHENTICATION_DESIGN.md)).
- **Timestamps:** ISO-8601 UTC strings (`2026-12-08T10:30:00Z`).
- **Identifiers:** UUID v4 strings.

### Standard Success Envelope (List / Paginated)
```json
{
  "items": [
    { "id": "550e8400-e29b-41d4-a716-446655440000", "name": "Retail Sales" }
  ],
  "pagination": {
    "page": 1,
    "page_size": 50,
    "total_items": 142,
    "total_pages": 3
  }
}
```

### Standard Error Envelope
```json
{
  "error": {
    "code": "DATASET_INVALID_FORMAT",
    "message": "Unsupported file type. Please upload a .csv, .xlsx, or .json file.",
    "details": {
      "field": "file",
      "allowed_extensions": [".csv", ".xlsx", ".json"]
    },
    "request_id": "req_9f8a7b6c5d"
  }
}
```

---

## 2. Core Endpoint Map by Release Version

### 2.1 System & Auth (`Phase 0` / `Version 1`)
> [!NOTE]
> Per `ADR-002.1` (`CONFIRMED`), **Supabase Auth** manages core identity, password hashing, and auth sessions via **Next.js Supabase SSR**, while **Next.js acts as the gateway to FastAPI**. The `/api/v1/auth/*` and `/api/v1/users/me/*` backend/gateway contracts below are `PROPOSED` interfaces supporting the `CONFIRMED` policies (current-password change verification, Active Sessions management, 30-day account deletion recovery, lost-email recovery, and security notifications).

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/health/live` | Liveness probe (`200 OK`) |
| `GET` | `/health/ready` | Readiness probe (DB/storage check) |
| `POST` | `/api/v1/auth/register` *(or Next.js SSR + Supabase Auth hook)* | Register via Supabase Auth + provision app user profile, personal workspace, & preferences |
| `POST` | `/api/v1/auth/login` *(Next.js SSR + Supabase Auth)* | Authenticate via Supabase Auth and establish secure SSR cookies |
| `POST` | `/api/v1/auth/logout` *(Next.js SSR + Supabase Auth)* | Revoke current session & clear SSR cookies |
| `POST` | `/api/v1/auth/forgot-password` *(Next.js SSR + Supabase Auth)* | Request recovery via registered email (neutral response) |
| `POST` | `/api/v1/auth/reset-password` *(Next.js SSR + Supabase Auth)* | Complete password reset (`12+` chars, `>= 128` supported) |
| `POST` | `/api/v1/auth/change-password` | Change password (`CONFIRMED`: requires current-password verification, revokes all other active sessions while preserving current session, emits security notification) |
| `GET` | `/api/v1/auth/sessions` | List active sessions for User Settings (`CONFIRMED` capability; `PROPOSED` route) |
| `DELETE` | `/api/v1/auth/sessions/{session_id}` | Revoke an individual active session (`CONFIRMED` capability; `PROPOSED` route) |
| `POST` | `/api/v1/auth/sessions/revoke-others` | Sign out all other devices while preserving current session (`CONFIRMED` capability; `PROPOSED` route) |
| `POST` | `/api/v1/auth/recovery/trusted-device` | Initiate trusted authenticated-device lost-email recovery (`CONFIRMED` policy; `PROPOSED` route) |
| `GET` | `/api/v1/users/me` | Current user profile, deletion status, & preferences (`theme`: `light` \| `dark` \| `system`) |
| `PATCH` | `/api/v1/users/me` | Update profile or preferences (`theme`, `default_page_size`, `date_format`) |
| `POST` | `/api/v1/users/me/delete` | Request account deletion entering the `CONFIRMED` **30-day recovery period** (`PROPOSED` route) |
| `POST` | `/api/v1/users/me/recover` | Cancel pending account deletion within the 30-day recovery period (`PROPOSED` route) |

### 2.2 Overview & Projects (`Version 1`)
| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/v1/overview` | Real counts, recent datasets, quality summary, recent activity |
| `GET` | `/api/v1/projects` | List user's projects (filter `active` / `archived`) |
| `POST` | `/api/v1/projects` | Create project |
| `GET` | `/api/v1/projects/{project_id}` | Get project details |
| `PATCH` | `/api/v1/projects/{project_id}` | Rename / update / archive project |
| `DELETE` | `/api/v1/projects/{project_id}` | Delete project and owned resources |
| `GET` | `/api/v1/projects/{project_id}/history` | Chronological project activity events |

### 2.3 Datasets & Jobs (`Version 1`)
| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/v1/projects/{project_id}/datasets` | List datasets in project (search/filter) |
| `POST` | `/api/v1/projects/{project_id}/datasets/upload` | Upload CSV, XLSX, or JSON (`multipart/form-data`) |
| `GET` | `/api/v1/datasets/{dataset_id}` | Dataset metadata, canonical status, & versions list |
| `PATCH` | `/api/v1/datasets/{dataset_id}` | Rename dataset (`CONFIRMED` capability; `PROPOSED` route path) |
| `GET` | `/api/v1/datasets/{dataset_id}/download` | Authenticated download stream of immutable original file (`CONFIRMED` capability; `PROPOSED` route path) |
| `GET` | `/api/v1/datasets/{dataset_id}/versions/{version_id}/schema` | Column names, types, null counts |
| `GET` | `/api/v1/datasets/{dataset_id}/versions/{version_id}/preview` | Paginated rows (`?page=1&page_size=50`) |
| `DELETE` | `/api/v1/datasets/{dataset_id}` | Delete dataset & versions |
| `GET` | `/api/v1/jobs/{job_id}` | Poll background job canonical status (`queued`, `running`, `succeeded`, `failed`, `cancelled`) & progress |

### 2.4 Data Cleaning (`Version 2`)
| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/v1/datasets/{dataset_id}/versions/{version_id}/cleaning/preview` | Preview before/after diff without saving |
| `POST` | `/api/v1/datasets/{dataset_id}/versions/{version_id}/cleaning/apply` | Commit operation(s) and create new version |
| `POST` | `/api/v1/datasets/{dataset_id}/cleaning/undo` | Step active pointer back to previous version |
| `POST` | `/api/v1/datasets/{dataset_id}/cleaning/redo` | Step forward to undone version |
| `GET` | `/api/v1/datasets/{dataset_id}/cleaning/history` | List recorded cleaning operations |

### 2.5 SQL Lab (`Version 2`)
| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/v1/projects/{project_id}/queries/execute` | Validate & execute read-only DuckDB SQL |
| `GET` | `/api/v1/projects/{project_id}/queries/history` | List recent `query_runs` |
| `GET` | `/api/v1/projects/{project_id}/queries/saved` | List `saved_queries` |
| `POST` | `/api/v1/projects/{project_id}/queries/saved` | Save named query |
| `PATCH` | `/api/v1/queries/saved/{query_id}` | Update saved query |
| `DELETE` | `/api/v1/queries/saved/{query_id}` | Delete saved query |
| `GET` | `/api/v1/query-runs/{run_id}/export` | Stream query result as CSV |

### 2.6 EDA & Visualization Studio (`Version 3`)
| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/v1/datasets/{dataset_id}/versions/{version_id}/eda` | Trigger or fetch EDA computation |
| `GET` | `/api/v1/projects/{project_id}/visualizations` | List saved charts |
| `POST` | `/api/v1/projects/{project_id}/visualizations` | Save chart configuration |
| `POST` | `/api/v1/visualizations/render-data` | Compute aggregated series data for Plotly |
| `PATCH` / `DELETE` | `/api/v1/visualizations/{viz_id}` | Update or delete saved visualization |

### 2.7 Dashboards & Reports (`Version 4`)
| Method | Endpoint | Purpose |
|---|---|---|
| `GET` / `POST` | `/api/v1/projects/{project_id}/dashboards` | List or create dashboard |
| `GET` / `PATCH` / `DELETE` | `/api/v1/dashboards/{dashboard_id}` | Fetch, update layout/widgets/filters, or delete |
| `POST` | `/api/v1/dashboards/{dashboard_id}/query` | Evaluate all dashboard widgets with active filters |
| `GET` / `POST` | `/api/v1/projects/{project_id}/reports` | List or generate report (PDF / XLSX / CSV) |
| `GET` | `/api/v1/reports/{report_id}/download` | Authenticated download stream (`Content-Disposition: attachment`) |

---

## 3. Detailed Example Contracts (`PROPOSED`)

> [!NOTE]
> The route paths, request/response payloads, and field shapes below are **`PROPOSED`** contracts designed to implement the **`CONFIRMED`** dataset management and authentication capabilities.

### 3.1 Rename Dataset (`PATCH /api/v1/datasets/{dataset_id}`) — `PROPOSED`
- **Authentication & Gateway:** Browser sends Next.js SSR session cookie; Next.js gateway forwards verified Supabase access token to FastAPI (with Origin/Referer and CSRF checks on cookie mutations).
- **Authorization:** FastAPI verifies the Supabase access token (`PENDING` / `PROPOSED` JWT signing-key & revocation details), resolves `current_workspace.id`, and verifies `dataset.workspace_id == current_workspace.id`.

**Request Body:**
```json
{
  "name": "Retail Sales 2025 (Cleaned)"
}
```
- `name` is trimmed; must be non-empty (`1–160` characters, matching `datasets.name` `VARCHAR(160)`).

**Success Response (`200 OK`):**
```json
{
  "id": "6f8c2a10-4b21-4e9d-9a11-1234567890ab",
  "project_id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "Retail Sales 2025 (Cleaned)",
  "source_format": "csv",
  "status": "ready",
  "updated_at": "2026-12-16T10:35:00Z"
}
```

**Error Responses:**
- `401 Unauthorized`: Missing, expired, or revoked session cookie.
- `404 Not Found`: Dataset ID does not exist or belongs to a different user's workspace (hides cross-user resource existence).
- `422 Unprocessable Entity`: Blank name, name exceeding 160 characters, or invalid JSON field.
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Dataset name must be between 1 and 160 characters.",
    "details": { "field": "name" },
    "request_id": "req_rename_01"
  }
}
```

---

### 3.2 Download Original Dataset (`GET /api/v1/datasets/{dataset_id}/download`) — `PROPOSED`
- **Authentication:** Requires valid authenticated request via Next.js SSR gateway + verified Supabase access token in FastAPI (never expose public/static `/storage/...` URLs).
- **Authorization:** Server verifies `dataset.workspace_id == current_workspace.id` before resolving `datasets.original_file_id` in `stored_files`.
- **Immutable Original File Guarantee:** Streams the **preserved original uploaded file** (`.csv`, `.xlsx`, or `.json`) byte-for-byte from object storage—**never** a transformed Parquet snapshot or modified cleaning version.

**Success Response (`200 OK` Binary/File Stream):**
- `Content-Type`: Stored original MIME type (e.g., `text/csv; charset=utf-8`, `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`, or `application/json`)
- `Content-Disposition`: `attachment; filename="<sanitized_original_filename>"`
- `X-Content-Type-Options`: `nosniff`
- `Cache-Control`: `private, no-store`

**Error Responses:**
- `401 Unauthorized`: Unauthenticated request.
- `404 Not Found` (or `403 Forbidden` without leaking storage paths): Dataset does not exist, belongs to another user's workspace, or original file is unavailable.

---

### 3.3 Change Password (`POST /api/v1/auth/change-password`) — `PROPOSED` Contract (`CONFIRMED` Policies)
- **Authentication & Gateway:** Requires active Next.js SSR session + verified Supabase access token + Origin/Referer / CSRF checks.
- **Validation & Security Rules (`CONFIRMED` — aligned with [Authentication Design](../05-security/AUTHENTICATION_DESIGN.md)):**
  - `current_password` must be verified against the user's current credentials via **Supabase Auth** (which manages password hashing).
  - `new_password` must be at least **12 characters**, support passwords of **at least 128 characters**, and **never be silently truncated** (inputs exceeding maximum supported length return a clear validation error).

**Request Body:**
```json
{
  "current_password": "CurrentStrongPassphrase12!",
  "new_password": "UpdatedEvenStrongerPassphrase34!"
}
```

**Success Response (`200 OK`) & Session Handling (`CONFIRMED`):**
- Password is updated through **Supabase Auth** (`CONFIRMED` — Supabase manages password hashing).
- **All other active sessions are revoked while safely preserving the current session**, and an appropriate **security notification** is dispatched (`CONFIRMED`). *(Exact immediate revocation enforcement mechanics for in-flight JWTs remain `PENDING` / `PROPOSED`.)*
```json
{
  "message": "Password updated successfully. Other active sessions have been signed out."
}
```

**Error Responses:**
- `400 Bad Request` / `401 Unauthorized`: Current password is incorrect (or session/access token is invalid, expired, or revoked).
```json
{
  "error": {
    "code": "INVALID_CURRENT_PASSWORD",
    "message": "The current password you entered is incorrect.",
    "details": { "field": "current_password" },
    "request_id": "req_pw_02"
  }
}
```
- `422 Unprocessable Entity`: `new_password` is shorter than 12 characters, exceeds maximum length (rejected without truncation), or fails input validation.

---

## 4. HTTP Status Code Standards

| Code | Meaning | Usage |
|---|---|---|
| `200` | OK | Successful read, update, or synchronous query |
| `201` | Created | Resource created synchronously (project, saved query, visualization) |
| `202` | Accepted | Async job queued (upload profiling, heavy EDA, PDF report) |
| `400` / `422` | Validation Error | Invalid payload, unsupported file, or invalid SQL syntax |
| `401` | Unauthorized | Missing or expired session |
| `403` | Forbidden | Authenticated user lacks ownership of requested resource (or `404` to avoid ID probing) |
| `404` | Not Found | Resource does not exist or is not accessible to user |
| `413` | Payload Too Large | Upload exceeds max file size limit |
| `429` | Too Many Requests | Rate limit exceeded (login, uploads, query bursts) |
| `500` / `504` | Server / Timeout Error | Unhandled server failure or SQL execution timeout |

---

## Related Documents

- [Backend Architecture](./BACKEND_ARCHITECTURE.md)
- [Authorization Design](../05-security/AUTHORIZATION_DESIGN.md)
- [SQL Engine Design](../04-database-and-data/SQL_ENGINE_DESIGN.md)
