# Authentication Design

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (`ADR-002.1`: Supabase Auth + Supabase PostgreSQL & Approved Security Policies) / `PENDING` & `PROPOSED` (Operational & Token-Enforcement Specs)  

---

## Simple Explanation

**Authentication** answers "Who are you?" when someone signs up, signs in, changes their password, manages active devices, or recovers their account. Instead of writing our own password-hashing and reset-token code—or storing tokens in browser `localStorage`—**Supabase Auth** handles authentication and password hashing, **Supabase PostgreSQL** stores both auth and application data, **Next.js** manages SSR session cookies and acts as the gateway to **FastAPI**, and **FastAPI** verifies Supabase access tokens and checks workspace ownership. Heavy analytics processing remains completely separate.

---

## 1. Authentication Architecture (`CONFIRMED` — `ADR-002.1`)

Per formally approved **`ADR-002.1`**, the platform authentication architecture is:

- **Supabase Auth** manages authentication (sign-up, sign-in, password hashing, password recovery, session management).
- **Supabase PostgreSQL** stores authentication-related data (`auth.*` schema managed by Supabase) and application data (`public.*` tables).
- **Next.js** uses **Supabase SSR** integration, secure cookies, and session refresh, and acts as the **gateway to FastAPI**.
- **FastAPI** verifies Supabase access tokens and enforces application-level authorization (`ADR-006` personal workspace ownership).
- **Analytics processing remains separate** (isolated DuckDB, Pandas, and NumPy worker contexts per `ADR-004`).

```mermaid
sequenceDiagram
    participant B as Browser
    participant NX as Next.js (Supabase SSR + Gateway)
    participant SA as Supabase Auth
    participant PG as Supabase PostgreSQL
    participant API as FastAPI Backend

    B->>NX: Sign In / Authenticated Action (Secure SSR Cookies)
    NX->>SA: Authenticate / Refresh Session via Supabase SSR
    SA->>PG: Read/Write auth.users & auth.sessions
    SA-->>NX: Access Token + Refresh Token (Stored in Secure SSR Cookies)
    NX->>API: Forward Request + Supabase Access Token (Next.js Gateway)
    API->>API: Verify Access Token & Revocation Policy (PENDING/PROPOSED)
    API->>PG: Resolve User & Enforce Workspace Ownership (ADR-006)
    API-->>NX: JSON Response (or Error Envelope)
    NX-->>B: Rendered Page / JSON Response
```

### Next.js SSR Gateway & Cookie Rules (`CONFIRMED` Architecture / `PROPOSED` Hardening)
- **No `localStorage` Tokens (`CONFIRMED`):** Browser scripts must never persist access or refresh tokens in `localStorage` or `sessionStorage`.
- **Supabase SSR Cookies (`CONFIRMED`):** Next.js uses `@supabase/ssr` (or official Supabase SSR integration) to store session state in secure cookies and refresh expiring tokens server-side/in middleware.
- **Gateway Pattern (`CONFIRMED`):** Browser requests route through Next.js acting as the gateway to FastAPI, attaching the verified Supabase access token for FastAPI validation.
- **Cookie & Transport Hardening (`PROPOSED`):**
  - `HttpOnly` and `Secure` (`HTTPS`-only in staging/production; `http://localhost` only in local dev), `SameSite=Lax`, `Path=/`, no broad wildcard `Domain`.
  - **Important Security Clarification:** `HttpOnly` cookies reduce JavaScript-based session-token theft, **but they do not make the application immune to XSS**. Strict React output escaping, zero `dangerouslySetInnerHTML` on untrusted data, and Content Security Policy (CSP) headers remain mandatory.
- **CSRF & Origin Protections (`PROPOSED`):** Enforce `SameSite=Lax` alongside `Origin` / `Referer` validation (and CSRF token verification where needed) on all cookie-authenticated state-changing requests (`POST`, `PUT`, `PATCH`, `DELETE`). If cross-origin API calls are ever used, configure exact-origin CORS (`FRONTEND_URL` only—never `*` with credentials).

---

## 2. Version 1 Authentication Flows (`CONFIRMED` Functional Scope)

Initial Version 1 authentication covers the following capabilities (`CONFIRMED`):
1. **Register with name, email, and password** (UI: `/auth/sign-up`) — Create user via Supabase Auth and provision application user profile, personal `workspace`, and default `user_preferences` in Supabase PostgreSQL atomically/reliably (`PROPOSED` trigger/transaction provisioning pattern).
2. **Login using email and password** (UI: `/auth/sign-in`) — Authenticate via Supabase Auth and establish Next.js SSR cookie session.
3. **Password hashing** — Managed exclusively by **Supabase Auth** (`CONFIRMED`); application code never hashes, stores, or logs plaintext passwords.
4. **Logout** — Sign out via Next.js / Supabase Auth, revoke the active session, and clear SSR cookies.
5. **Change Password** (UI: `/app/settings`) — Require **current-password verification**, enforce password rules, update password via Supabase Auth, **revoke all other active sessions while safely preserving the current session**, and emit a security notification.
6. **Forgot-Password & Reset-Password** (UI: `/auth/forgot-password` & `/auth/reset-password`) — Deliver recovery link via configured email flow (`PENDING` custom email provider) with neutral non-enumerating UI responses.
7. **Active Sessions Management** (UI: `/app/settings`) — View active sessions, **revoke individual sessions**, and **sign out all other devices**.
8. **Account Deletion with 30-Day Recovery Period** (UI: `/app/settings`) — Initiate account deletion entering a **30-day recovery period** before permanent purge, revoke sessions, and allow recovery within 30 days.
9. **Lost-Email Recovery** — Support **normal email recovery**, **trusted authenticated-device recovery**, and **future manual support-assisted recovery** (`DEFERRED` operational workflow).
10. **Security Notifications** — Deliver appropriate notifications for security-sensitive actions (e.g., password change, recovery/email change, session revocation).

> [!NOTE]
> **Email Verification (`DEFERRED`):** Email address verification on sign-up remains intentionally **deferred** (not permanently excluded) until an appropriate email delivery provider is selected and configured.  
> **Manual Support-Assisted Recovery (`DEFERRED` / Future):** Included in the approved lost-email recovery model as a future support capability; do not build unapproved enterprise admin panels or fake support workflows in Version 1.

---

## 3. Approved Security Policies (`CONFIRMED`)

### 3.1 Password Policy & Hashing
- **Minimum Password Length:** **12 characters** (`CONFIRMED`).
- **Long Passphrase Support:** Support passwords of **at least 128 characters** (`CONFIRMED`), and **prohibit silent password truncation** (reject inputs exceeding maximum supported length with a clear validation error).
- **Hashing:** **Supabase Auth manages password hashing** (`CONFIRMED`). Never implement custom password-hash storage or duplicate `password_hash` columns in application tables.

### 3.2 Password Change & Session Preservation
- **Current-Password Verification (`CONFIRMED`):** Password changes inside User Settings must require and verify the user's **current password** before applying the new password.
- **Selective Session Revocation & Current Session Preservation (`CONFIRMED`):** After a password change succeeds, **revoke all other active sessions** for the user while **preserving the current session through a safe session refresh or rotation** so the authenticated user is not unexpectedly locked out of their active flow.
- **Rate Limiting (`CONFIRMED` Policy / `PROPOSED` Thresholds):** Apply rate limiting to password-change attempts (alongside login and recovery flows).
- **Security Notification (`CONFIRMED`):** Send an appropriate security notification confirming the successful password change.

### 3.3 Active Sessions Management (`User Settings → Security → Active Sessions`)
- **Visibility (`CONFIRMED`):** Users can list and inspect their active sessions under **User Settings → Security → Active Sessions** (`/app/settings`), displaying:
  - **Device type and browser**
  - **Approximate location only when reliably available** *(never fabricate or guess location data)*
  - **Last active time**
  - **Current session indicator** clearly identifying the active session
- **Controls (`CONFIRMED`):**
  - **Revoke individual session:** Terminate a specific selected session without disturbing the current session.
  - **Sign out all other devices:** Revoke every active session except the current one while preserving the current session.
- **Security Notifications & Fast Revocation (`CONFIRMED` Goal / `PENDING` & `PROPOSED` Enforcement):** Provide appropriate security notifications on session revocation events, and **ensure revoked sessions lose access as quickly as technically possible**. Because FastAPI verifies stateless Supabase JWT access tokens, the exact **immediate session-revocation enforcement strategy** remains `PENDING` / `PROPOSED` (see Section 5).

### 3.4 Account Deletion & 30-Day Recovery Period
- **Identity Verification & Final Confirmation (`CONFIRMED`):** Account deletion must require **identity verification** (re-authentication / current-password verification) and an **explicit final confirmation** explaining the impact before proceeding.
- **Immediate Disablement & 30-Day Recovery Period (`CONFIRMED`):** Upon confirmation, **disable account access immediately**, **revoke active sessions**, and keep account and application data in a **restricted `pending_deletion` state for a 30-day recovery period** before permanent destruction.
- **Recovery Window (`CONFIRMED`):** Permit cancellation/recovery of the deletion request at any time during the 30-day recovery period, and send a security notification when deletion is requested or cancelled.
- **Permanent Purge & Completion Notice (`CONFIRMED` Outcome / `PENDING` & `PROPOSED` Mechanics):** After the 30-day recovery period expires without cancellation, **permanently delete authentication records (`auth.users`), application records (`public.*`), and uploaded files/derived artifacts in object storage**, and **notify the user after permanent deletion completes** (subject to configured email delivery). Exact **account deletion cleanup and retry strategy** and **backup retention and deletion handling** remain `PENDING` / `PROPOSED`.

### 3.5 Lost-Email Recovery
Supported recovery channels (`CONFIRMED` policy):
1. **Normal email recovery** (`Version 1`) — First use normal recovery through the registered email address (neutral non-enumerating confirmation and recovery link).
2. **Trusted authenticated-device recovery** (`Version 1` / `PROPOSED` UX flow) — If the user remains authenticated on a trusted device, allow **secure email change after additional identity verification**.
3. **Dual Email Notifications (`CONFIRMED`):** **Notify both the old and new email addresses where possible** when an email address or recovery channel changes.
4. **Future manual support-assisted recovery** (`DEFERRED` / Future) — May be introduced when support operations exist; do not build fake support workflows in Version 1.
5. **Anti-Spoofing Guardrail (`CONFIRMED`):** **Never recover an account based only on a username or email address.**

### 3.6 Security Notifications, Rate Limiting & Link Hardening
- **Security Notifications (`CONFIRMED` Requirement / `PENDING` Provider):** Notify users appropriately on security-relevant events (password changes, email/recovery changes, account deletion requests/cancellations, and session revocations).
- **Rate Limiting & Anti-Lockout (`PROPOSED`):** Apply rate limiting on sign-in, password change, and recovery endpoints keyed on client IP and normalized email using temporary `429 Too Many Requests` cooldowns—never permanent account lockouts.
- **Non-Enumerating Recovery Responses (`CONFIRMED` Principle):** Forgot-password / recovery submission must return neutral messages (`"If an account exists for that email, recovery instructions have been sent."`) so attackers cannot enumerate registered emails.
- **Recovery-Page Hardening (`PROPOSED`):** Always serve recovery links over **HTTPS** in staging/production, never log raw tokens or recovery URLs, serve `/auth/reset-password` with `Referrer-Policy: no-referrer`, and load no unnecessary third-party scripts or analytics pixels on recovery pages.

---

## 4. Long-Term Strategy (`CONFIRMED`)

- **Preferred Long-Term Providers:** Keep **Supabase Auth** and **Supabase PostgreSQL** as the preferred long-term authentication and database providers.
- **Independent Scaling:** Scale Supabase compute, storage, and database capacity as necessary, optimize database performance (indexing, pooling, query tuning), and **scale analytics workers (DuckDB, Pandas, NumPy) independently** from the authentication and web gateway layers.

---

## 5. Pending, Proposed & Deferred Specifications

> [!IMPORTANT]
> The items below are **NOT** confirmed. Do not invent final parameter values or mark them `CONFIRMED` until explicitly decided and documented.

| Item | Status | Latest Phase to Resolve | Notes / Scope to Finalize |
|---|---|---|---|
| **Exact access-token and refresh-token configuration** | `PENDING` / `PROPOSED` | `Phase 2` | Define Supabase Auth JWT access-token TTL, refresh-token expiry/rotation, and idle vs. absolute session timeout limits. |
| **Immediate session-revocation enforcement & exact implementation behavior** | `PENDING` / `PROPOSED` | `Phase 2` | Define how FastAPI and the Next.js gateway reject revoked sessions as quickly as technically possible rather than waiting for JWT expiry (e.g., short JWT TTL + revocation/session-version verification). |
| **JWT signing-key verification and rotation procedure** | `PENDING` / `PROPOSED` | `Phase 2` | Define FastAPI verification method (JWKS asymmetric keys vs. JWT secret), public-key caching, and zero-downtime key rotation procedure. |
| **Supabase RLS policies and FastAPI authorization responsibilities** | `PENDING` / `PROPOSED` | `Phase 2` | Define Row Level Security (`RLS`) policies on `public.*` Supabase PostgreSQL tables and clarify FastAPI's token-to-workspace authorization boundary (`ADR-006`). |
| **Email provider and delivery configuration** | `PENDING` | `Phase 7` *(staging/prod)* | Select transactional email / custom SMTP provider (e.g., Resend, Postmark, AWS SES) for Supabase Auth recovery emails and security notifications in staging/production (local dev uses console/dev mailpit). |
| **Reliable cross-system account deletion and retry handling** | `PENDING` / `PROPOSED` | `Phase 7` / `Phase 17` | Define scheduled post-30-day purge job, idempotent cross-store deletion order (Object Storage + Supabase PostgreSQL + Supabase Auth), and failure retry / dead-letter handling. |
| **Backup retention and deletion from backups** | `PENDING` / `PROPOSED` | `Phase 17` | Define Supabase PostgreSQL backup/PITR retention window and how permanently purged deleted accounts (post-30-day recovery) age out of backups. |
| **Email verification on sign-up** | `DEFERRED` | Post-Email Config | Intentionally deferred (not permanently excluded) until email delivery configuration is finalized. |
| **Manual support-assisted lost-email recovery** | `DEFERRED` | Future Ops | Future operational support workflow; out of Version 1 interactive scope. |

---

## Related Documents

- [Security Requirements](./SECURITY_REQUIREMENTS.md)
- [Authorization Design](./AUTHORIZATION_DESIGN.md)
- [Data Privacy](./DATA_PRIVACY.md)
- [Database Design](../04-database-and-data/DATABASE_DESIGN.md)
- [Architecture Decisions (ADR-002 / ADR-002.1)](../03-architecture/ARCHITECTURE_DECISIONS.md#adr-002--adr-0021-authentication--database-architecture-supabase-auth--supabase-postgresql)
- [Project Context](../09-quality-and-planning/PROJECT_CONTEXT.md)