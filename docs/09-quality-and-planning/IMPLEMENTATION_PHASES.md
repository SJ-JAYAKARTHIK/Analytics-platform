# Master Implementation Phases (Versions 1–7)

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Phased Structure & Stop Gates) / `PROPOSED` & `PENDING` (Phase-Gated Technical Decisions Noted Per Phase)  
**Last Updated:** 2026-12-16  

---

## Simple Explanation

This document is the **self-contained step-by-step build manual** for the entire Analytics Platform across **Versions 1–7**. Each phase is designed so the project owner can simply instruct Antigravity—for example, `"Start Implementation Phase 1."`—and Antigravity has every rule, prerequisite, file target, API contract, security check, test requirement, and stop gate needed to execute **that phase alone** cleanly and safely.

---

## Mandatory Antigravity Execution Protocol (`CONFIRMED`)

When the project owner says **`"Start Implementation Phase N."`** (for example, `"Start Implementation Phase 1."`), Antigravity **MUST** follow this exact 12-step protocol:

1. **Read This Guide:** Read `docs/09-quality-and-planning/IMPLEMENTATION_PHASES.md` and locate **Phase `N`**.
2. **Read Progress Tracker:** Read [IMPLEMENTATION_PROGRESS.md](./IMPLEMENTATION_PROGRESS.md) and confirm Phase `N` is eligible (`NOT_STARTED` or resuming `IN_PROGRESS` with prerequisites `COMPLETED`).
3. **Read Every Required Document:** Read all documents listed under Phase `N`'s **Required Documentation to Read** section and the [Decision Register](./PROJECT_CONTEXT.md#24-decision-register-proposed-pending--deferred-items).
4. **Inspect Current Repository State:** Inspect existing code, configuration, migrations, and previous-phase outputs in the workspace.
5. **Check Prerequisites & Unresolved Decisions:**
   - Verify every prerequisite phase in `IMPLEMENTATION_PROGRESS.md` is `COMPLETED`.
   - Verify every owner-approval decision (`DEC-*`) gated on or before Phase `N` is resolved.
   - **If any prerequisite or required owner decision is incomplete/unapproved:** **STOP immediately**, set/keep the phase status as `BLOCKED` (if attempted), explain the exact blocker and recommended options, and wait for the project owner. **Never bypass blockers or silently approve `PROPOSED`/`PENDING` decisions.**
6. **Implement Only Phase `N`:** Write code strictly within Phase `N`'s scope and **Explicit Exclusions**. Do not perform unrelated refactoring or build future-phase features.
7. **Follow Approved Architecture & Security Rules:** Enforce `ADR-001` (modular monolith), `ADR-002.1` (Supabase Auth + Supabase PostgreSQL + Next.js SSR gateway + FastAPI token verification), `ADR-006` (single-owner personal workspace isolation), light-first + Dark/System theme rules, and no fake/mocked UI controls.
8. **Run Required Tests & Quality Checks:** Execute all static checks, linters, type checks, unit tests, integration tests, security/isolation tests, and browser/E2E checks required for Phase `N`.
9. **Fix Defects Introduced by Phase `N`:** Fix every failing check or defect before considering the phase ready. Never claim a feature works unless it has been implemented and tested after the final edit.
10. **Update Documentation & Progress:** Update affected docs (if contracts/schemas evolved) and update [IMPLEMENTATION_PROGRESS.md](./IMPLEMENTATION_PROGRESS.md) (`COMPLETED` only if *all* acceptance criteria and tests pass).
11. **Report Results Clearly:** Report changed/created files, completed tasks, exact test/command outputs, and any remaining issues or next-phase prerequisites.
12. **STOP and Wait:** **Never automatically start Phase `N + 1`.** Stop and wait for explicit instruction from the project owner.

---

## Phase Overview (17 Phases Across Versions 1–7)

| Phase | Title | Version | Gating Decisions (`PROJECT_CONTEXT.md`) |
|---|---|---|---|
| **Phase 1** | Project Foundation and Development Environment | `V1 Foundation` | `DEC-001`, `DEC-009`, `DEC-012` |
| **Phase 2** | Supabase Integration and Authentication | `Version 1` | `DEC-001`–`DEC-005` |
| **Phase 3** | Application Shell and User Settings | `Version 1` | `DEC-006`, `DEC-007` |
| **Phase 4** | Personal Workspace and Projects | `Version 1` | `DEC-007` |
| **Phase 5** | Dataset Storage and Upload | `Version 1` | `DEC-008`, `DEC-013` *(dispatcher)* |
| **Phase 6** | Dataset Management and Preview | `Version 1` | `DEC-008`, `DEC-009` |
| **Phase 7** | Version 1 Integration, Security and Release Readiness | `Version 1` | `DEC-010`, `DEC-011`, `DEC-016` *(staging)*, `DEC-017` |
| **Phase 8** | Version 2: Data Cleaning | `Version 2` | `DEC-013` *(queue if needed)* |
| **Phase 9** | Version 2: SQL Lab | `Version 2` | `DEC-014` (`ADR-004`), `DEC-015` (`ADR-007`) |
| **Phase 10** | Version 3: Exploratory Data Analysis | `Version 3` | — |
| **Phase 11** | Version 3: Visualization Studio | `Version 3` | — |
| **Phase 12** | Version 4: Dashboards | `Version 4` | — |
| **Phase 13** | Version 4: Reports | `Version 4` | — |
| **Phase 14** | Version 5: AI Data Analyst | `Version 5` | `DEC-020` |
| **Phase 15** | Version 6: Machine Learning Lab | `Version 6` | — |
| **Phase 16** | Version 7: Data Pipelines | `Version 7` | — |
| **Phase 17** | Final Platform Quality and Production Readiness | `Versions 1–7` | `DEC-016` *(prod)*, `DEC-017`, `DEC-018` |

---

## PHASE 1 — Project Foundation and Development Environment

### 1. Phase Number and Title
**Phase 1 — Project Foundation and Development Environment**

### 2. Version Association
`Phase 0 / Version 1 Foundation`

### 3. Purpose
Establish the clean, reproducible Next.js + FastAPI modular-monolith project skeleton, code quality tooling, environment handling, native Windows Python 3.12 virtual environment setup, and baseline health checks before implementing business features. *(Per owner decision, local development runs natively on Windows without Docker Desktop, WSL2, or Ubuntu.)*

### 4. Scope and Expected User-Visible Result
- Developers can boot the Next.js (`frontend/src/`) server (`npm run dev`) and FastAPI (`backend/app/`) server (`uvicorn` inside `backend/.venv` using Python 3.12) natively on Windows.
- Opening `http://localhost:3000` displays a clean placeholder/status shell using the confirmed `Inter` font and `#F7F9FC` / `#315CEB` tokens (no fake business pages).
- `GET /health/live` returns `200 OK` and `GET /health/ready` checks baseline readiness.

### 5. Prerequisites
- Owner sign-off on Phase 0 documentation & readiness to begin Phase 1.
- Local tooling available on native Windows: Git, Node.js & npm, Python 3.12+ (preserving any existing Python 3.9.x installation and isolating project dependencies in a Python virtual environment; Docker Desktop and WSL2/Ubuntu skipped).

### 6. Required Documentation to Read
- [PROJECT_CONTEXT.md](./PROJECT_CONTEXT.md)
- [SYSTEM_ARCHITECTURE.md](../03-architecture/SYSTEM_ARCHITECTURE.md)
- [FRONTEND_ARCHITECTURE.md](../03-architecture/FRONTEND_ARCHITECTURE.md)
- [BACKEND_ARCHITECTURE.md](../03-architecture/BACKEND_ARCHITECTURE.md)
- [DEPLOYMENT_ARCHITECTURE.md](../08-infrastructure/DEPLOYMENT_ARCHITECTURE.md)
- [DESIGN_SYSTEM.md](../02-design/DESIGN_SYSTEM.md)

### 7. Features to Implement
- `frontend/src/` Next.js App Router + React + TypeScript + Tailwind CSS + ESLint skeleton.
- `backend/app/` FastAPI modular monolith skeleton with `core/config.py`, `core/logging.py`, `core/exceptions.py`, `/health/live`, `/health/ready`, and Alembic setup.
- Updated `.env.example` template aligned with `ADR-002.1` and `ADR-005` (`DEC-001`).
- Native Windows local dev workflow (`backend/.venv` with Python 3.12 + `uvicorn` and `frontend/` with Node.js) without local Docker Desktop, WSL2, or premature Redis/Celery (`ADR-005`).
- Baseline automated tests (`pytest`, `tsc --noEmit`, `eslint`).

### 8. Frontend Tasks
- [ ] Initialize Next.js App Router project in `frontend/` using TypeScript (`strict: true`), Tailwind CSS, ESLint (`next/core-web-vitals`), and `src/` directory layout.
- [ ] Configure `Inter` and `JetBrains Mono` fonts in `frontend/src/app/layout.tsx` and base light-theme CSS variables in `globals.css`.
- [ ] Create typed frontend env loader (`src/lib/config.ts`) reading only safe public vars (`NEXT_PUBLIC_*`).
- [ ] Create placeholder root `src/app/page.tsx` confirming app boot and linking cleanly once Phase 2/3 pages exist.
- [ ] Configure Vitest + React Testing Library baseline (`DEC-012`).

### 9. Backend Tasks
- [ ] Initialize Python 3.12+ FastAPI project in `backend/` inside a dedicated virtual environment (`backend/.venv`, created via `py -3.12 -m venv .venv` or `C:\Users\uday0\AppData\Local\Programs\Python\Python312\python.exe -m venv .venv`) with `pyproject.toml`, Ruff, mypy, and pytest.
- [ ] Create `app/main.py` with CORS allowlisting exact `FRONTEND_URL`, correlation `request_id` middleware, and standard error envelope (`DEC-009`).
- [ ] Create `app/core/config.py` (Pydantic Settings) and `app/core/logging.py` (structured JSON logger with secret redaction).
- [ ] Create `app/api/v1/router.py` and health endpoints (`GET /health/live`, `GET /health/ready`).
- [ ] Scaffold empty domain package directories under `app/domains/` (`auth`, `users`, `workspaces`, `projects`, `datasets`, `jobs`, `audit`).

### 10. Database and Storage Tasks
- [ ] Initialize `backend/alembic/` configuration (`alembic.ini`, `env.py`) pointing to `DATABASE_URL` (no business tables migrated yet).
- [ ] Update `.env.example` (per `DEC-001` and `DEPLOYMENT_ARCHITECTURE.md` §4.1) to include Supabase placeholders (`NEXT_PUBLIC_SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY`, `SUPABASE_URL`, `SUPABASE_SECRET_KEY`, `SUPABASE_JWKS_URL`, `DATABASE_URL`) and `BACKEND_INTERNAL_URL`, removing legacy `AUTH_SECRET` and active `REDIS_URL` placeholders.
- [ ] Document native Windows local run commands (`backend/.venv` + `uvicorn`, `frontend/` + `npm run dev`) without requiring local Docker Desktop or WSL2.

### 11. API Contracts
- `GET /health/live` → `200 OK`: `{"status": "ok"}`
- `GET /health/ready` → `200 OK` (or `503` if configured DB unreachable): `{"status": "ready", "checks": {"database": "ok"}}`
- Standard error envelope on unhandled/HTTP errors: `{"error": {"code", "message", "details", "request_id"}}`.

### 12. Security Requirements
- Never commit `.env`, real secrets, or private datasets.
- Never expose `SUPABASE_SECRET_KEY`, DB URLs, or backend secrets in `NEXT_PUBLIC_*`.
- Configure strict CORS (`FRONTEND_URL` exact origin only) and baseline security headers (`X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy`).

### 13. Error and Loading States
- Structured JSON error envelope (`request_id`, no stack traces) on backend errors; Next.js `error.tsx` and `loading.tsx` root boundaries.

### 14. Responsive and Accessibility Requirements
- Root layout renders cleanly at `375px`, `768px`, and `1280px+` with visible focus ring CSS rules (`focus-visible`).

### 15. Testing Requirements
- `pytest` unit/integration tests for `/health/live`, `/health/ready`, and standard error envelope formatting.
- Frontend `eslint`, `tsc --noEmit`, `next build`, and baseline Vitest render test pass.
- Backend `ruff check` and `mypy` pass.

### 16. Acceptance Criteria
- [ ] Frontend (`npm run dev` / `next build`) and backend (`uvicorn` inside Python 3.12 `backend/.venv`) boot cleanly natively on Windows.
- [ ] `GET /health/live` returns `200 OK` with `request_id` header/log correlation.
- [ ] All linters, type checks, and baseline tests pass.
- [ ] Zero secrets or business-feature mockups exist in the codebase.

### 17. Definition of Done
All Section 16 criteria pass, `IMPLEMENTATION_PROGRESS.md` is updated to `COMPLETED` for Phase 1, and changed files/test outputs are reported.

### 18. Explicit Exclusions
- Do **not** build authentication screens, Supabase Auth flows, database business tables, Overview, Projects, Datasets, or any V2–V7 features.
- Do **not** install Redis, Celery, ARQ, CodeMirror, Plotly, or Scikit-learn yet.

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`
- `README.md` (run instructions if commands finalized)
- `.env.example` (aligned per `DEC-001`)

### 20. Risks and Unresolved Decisions
- `DEC-001`: `.env.example` alignment (straightforward alignment with `ADR-002.1` & `ADR-005`).
- `DEC-009` & `DEC-012`: Error envelope & test tooling confirmation.

**STOP CONDITION:** Stop immediately after Phase 1 verification and report results. Do **not** start Phase 2 without explicit project-owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 1."`

---

## PHASE 2 — Supabase Integration and Authentication

### 1. Phase Number and Title
**Phase 2 — Supabase Integration and Authentication**

### 2. Version Association
`Version 1`

### 3. Purpose
Implement complete, secure authentication using **Supabase Auth**, **Supabase PostgreSQL**, **Next.js Supabase SSR gateway**, and **FastAPI token verification** (`ADR-002.1`), including all approved password, recovery, Active Sessions, and 30-day account deletion policies.

### 4. Scope and Expected User-Visible Result
- Public auth pages (`/auth/sign-up`, `/auth/sign-in`, `/auth/forgot-password`, `/auth/reset-password`) and OAuth callbacks (**Email/Password**, **Google OAuth**, and **GitHub OAuth**) work end-to-end against Supabase Auth + Supabase PostgreSQL.
- Registering or signing in with OAuth provisions `public.users`, `public.user_preferences`, and personal `public.workspaces` (`ADR-006`) via **backend-managed provisioning** (no `auth.users` DB triggers).
- Protected `/app/*` routes redirect unauthenticated browsers to `/auth/sign-in`; a minimal protected `/app/overview` confirms SSR session handling while deferring the complete App Shell and full User Settings UI to Phase 3; FastAPI rejects unauthenticated/invalid/revoked tokens with `401`.
- Password change, Active Sessions listing/revocation (`DEC-003` Option 3B), lost-email recovery (normal email + trusted-device email change), and 30-day account deletion/recovery APIs work securely.

### 5. Prerequisites
- **Phase 1** `COMPLETED`.
- **Hosted Supabase Dev Project:** Because local Docker Desktop (`supabase start`) is skipped on native Windows, a hosted Supabase Auth + Supabase PostgreSQL dev project (`NEXT_PUBLIC_SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY`, `SUPABASE_URL`, `SUPABASE_SECRET_KEY`, `SUPABASE_JWKS_URL`, `DATABASE_URL`, `FRONTEND_URL`, `BACKEND_INTERNAL_URL`) must be configured in root `.env` / `frontend/.env.local`.
- **Owner Approvals Resolved (`CONFIRMED`):**
  - `DEC-002`: Keep existing `1-hour` access-token expiry and `10-second` refresh-token reuse interval with rotation on Supabase Free (no configurable idle/absolute limits assumed).
  - `DEC-003`: **Option 3B — App-managed session revocation** (`public.*` session/revocation tracking + `tokens_valid_after` + `public.users.status`).
  - `DEC-004`: **ES256** public signing keys via **JWKS** (`SUPABASE_JWKS_URL`) with safe key rotation.
  - `DEC-005`: **Strict PostgREST RLS Deny-All** on all `public.*` application tables + **backend-managed user provisioning** (no `auth.users` triggers) + FastAPI `ADR-006` ownership checks.

### 6. Required Documentation to Read
- [AUTHENTICATION_DESIGN.md](../05-security/AUTHENTICATION_DESIGN.md)
- [AUTHORIZATION_DESIGN.md](../05-security/AUTHORIZATION_DESIGN.md)
- [SECURITY_REQUIREMENTS.md](../05-security/SECURITY_REQUIREMENTS.md)
- [DATABASE_DESIGN.md](../04-database-and-data/DATABASE_DESIGN.md)
- [API_DESIGN.md](../03-architecture/API_DESIGN.md)
- [ARCHITECTURE_DECISIONS.md](../03-architecture/ARCHITECTURE_DECISIONS.md) (`ADR-002.1`, `ADR-006`)

### 7. Features to Implement
- `PUB-05` Sign Up (name, email, password `12+` min, `>= 128` supported; Google OAuth & GitHub OAuth sign-up/sign-in; Supabase hashing; backend-managed personal workspace provisioning).
- `PUB-06` Sign In, Sign Out, Next.js SSR cookie/refresh, minimal protected `/app/overview` session target (full App Shell & Settings UI deferred to Phase 3), & gateway forwarding.
- `PUB-07` Forgot/Reset Password & Lost-Email Recovery (normal email + trusted authenticated-device email change).
- `APP-ST-02` Change Password (current-password verification, revoke other sessions while preserving current via safe refresh/rotation, rate limit, notification).
- `APP-ST-05` Active Sessions management APIs (list device/browser/approx location if reliably available/last active/current marker, revoke single, sign out all others).
- `APP-ST-06` Account deletion request (`30-day` `pending_deletion`, identity verification + final confirmation, immediate disable & session revocation, cancel within 30 days, notification hooks).

### 8. Frontend Tasks
- [ ] Install and configure `@supabase/supabase-js` and `@supabase/ssr` for server components, middleware session refresh, and Next.js gateway route handlers (`src/lib/auth/`).
- [ ] Build `/auth/sign-up`, `/auth/sign-in`, `/auth/forgot-password`, `/auth/reset-password` pages (including Email/Password, Google OAuth, and GitHub OAuth flows) and a minimal protected `/app/overview` session view (deferring full App Shell & User Settings UI to Phase 3) with inline validation (`12+` min, `>= 128` supported without truncation, password visibility toggle, neutral forgot-password message).
- [ ] Implement Next.js gateway proxy (`src/app/api/[...path]/route.ts` or dedicated server gateway) attaching verified Supabase access token to FastAPI and enforcing Origin/Referer checks.
- [ ] Implement route protection middleware redirecting unauthenticated `/app/*` visits to `/auth/sign-in`.

### 9. Backend Tasks
- [ ] Implement Supabase access-token verification (`app/core/security.py`) per approved `DEC-004` (ES256 JWKS + rotation) and `DEC-003` (Option 3B app-managed session revocation check) + `pending_deletion`/`disabled` status block.
- [ ] Implement `current_user` and `current_workspace` dependencies (`ADR-006`).
- [ ] Implement `domains/auth/`, `domains/users/`, `domains/workspaces/`, and `domains/audit/` routers/services/repositories for provisioning, profile/preferences, password change, Active Sessions listing/revocation, trusted-device email change, and 30-day account deletion/recovery.
- [ ] Add rate limiting on auth/password/recovery endpoints (`429 Too Many Requests`) and security notification dispatch interface (console/dev mail in local dev; SMTP/provider hook for staging/prod).

### 10. Database and Storage Tasks
- [ ] Create Alembic migration 1 for `public.users` (linked 1:1 to `auth.users.id`, **no `password_hash`**), `public.user_preferences`, `public.workspaces`, `public.audit_events`, and `DEC-003` Option 3B app-managed session/revocation tables/columns.
- [ ] Apply Supabase RLS policies per approved `DEC-005` (**Strict PostgREST RLS Deny-All** on `public.*` tables blocking direct `anon`/`authenticated` PostgREST access).
- [ ] Ensure idempotent **backend-managed provisioning** of `users` + `user_preferences` + `workspaces` on sign-up/OAuth login (no `auth.users` DB triggers).

### 11. API Contracts
- `/api/v1/auth/register`, `/login`, `/logout`, `/forgot-password`, `/reset-password`, `/change-password`
- `/api/v1/auth/sessions`, `DELETE /api/v1/auth/sessions/{session_id}`, `POST /api/v1/auth/sessions/revoke-others`
- `/api/v1/auth/recovery/trusted-device`
- `/api/v1/users/me`, `PATCH /api/v1/users/me`, `POST /api/v1/users/me/delete`, `POST /api/v1/users/me/recover`

### 12. Security Requirements
- Zero tokens in `localStorage`/`sessionStorage`; `HttpOnly`, `SameSite=Lax`, `Secure` (prod) SSR cookies.
- Minimum `12` chars, `>= 128` chars supported without silent truncation; Supabase manages password hashing.
- Never recover account based only on username or email; notify old & new email addresses where possible on email change.
- `Referrer-Policy: no-referrer` and zero third-party scripts on `/auth/reset-password`.
- Log redaction: never log passwords, tokens, or recovery URLs.

### 13. Error and Loading States
- Disable double submission (`Signing in...`), clear inline field errors, neutral non-enumerating recovery messages, `401` redirect to Sign In, `429` cooldown messages.

### 14. Responsive and Accessibility Requirements
- Centered auth cards on `#F7F9FC`, full keyboard traversal, accessible `aria-label` on password visibility toggles, WCAG 2.1 AA contrast.

### 15. Testing Requirements
- Password policy tests (`< 12` rejected, `128+` accepted without truncation).
- Password change tests (wrong current password rejected, other sessions revoked, current session preserved via refresh/rotation, security notification triggered, rate limit enforced).
- Active sessions tests (individual revocation + sign-out all other devices lose access immediately per `DEC-003`).
- Account deletion tests (identity verification required, immediate access disablement + session revocation, 30-day recovery succeeds, post-period purge hook verified).
- Unauthenticated `401` and cross-user isolation tests on `/users/me` and `/sessions`.

### 16. Acceptance Criteria
- [ ] All auth flows work via Next.js SSR + Supabase Auth + FastAPI token verification.
- [ ] All approved security policies in `AUTHENTICATION_DESIGN.md` §3 pass automated tests.
- [ ] Zero custom password hashes or `localStorage` tokens exist.

### 17. Definition of Done
All Phase 2 tests and acceptance criteria pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED`.

### 18. Explicit Exclusions
- Do **not** implement the full Phase 3 App Shell (sidebar/top bar), full User Settings UI, Overview metrics, Projects CRUD, Dataset upload, email verification on sign-up (`DEFERRED`), or manual support-assisted recovery (`DEFERRED`).

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`, `API_DESIGN.md` (if exact gateway routes refined), `DATABASE_DESIGN.md` (if `DEC-003`/`DEC-005` adds RLS/revocation details).

### 20. Risks and Unresolved Decisions
- **Resolved (`DEC-002`–`DEC-005`):** 1h access / 10s reuse (`DEC-002`), Option 3B app-managed revocation (`DEC-003`), ES256 JWKS (`DEC-004`), Strict PostgREST RLS Deny-All + backend-managed provisioning (`DEC-005`).
- Documented limitation (`DEC-003` Option 3B): Out-of-band external revocations performed directly outside backend/gateway (e.g., Supabase Dashboard) remain bounded by the 1-hour JWT TTL.

**STOP CONDITION:** Stop after Phase 2 verification and report results. Do **not** start Phase 3 without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 2."`

---

## PHASE 3 — Application Shell and User Settings

### 1. Phase Number and Title
**Phase 3 — Application Shell and User Settings**

### 2. Version Association
`Version 1`

### 3. Purpose
Build the public website pages (Home, Features, Solutions, Learning Resources — no Pricing), the authenticated application shell (collapsible sidebar + top bar), initial Overview structure, and the complete User Settings experience.

### 4. Scope and Expected User-Visible Result
- Public site pages render cleanly with shared design tokens and **no Pricing link**.
- Authenticated users enter `/app/overview` inside the responsive `248px`/`72px` sidebar + `64px` top bar shell showing only Version 1 navigation items (no fake V2–V7 tabs).
- `/app/settings` provides Profile, Change Password, Active Sessions UI, Account Recovery & Notifications, Preferences, Theme (`Light` default, `Dark`, `System` persisted in DB), Account Deletion (`30-day` modal), and Sign Out.

### 5. Prerequisites
- **Phase 2** `COMPLETED`.
- Owner approval of `DEC-006` (Dark theme color tokens in `DESIGN_SYSTEM.md` §2.4).

### 6. Required Documentation to Read
- [DESIGN_SYSTEM.md](../02-design/DESIGN_SYSTEM.md)
- [INFORMATION_ARCHITECTURE.md](../02-design/INFORMATION_ARCHITECTURE.md)
- [UI_UX_SPECIFICATIONS.md](../02-design/UI_UX_SPECIFICATIONS.md)
- [RESPONSIVE_DESIGN.md](../02-design/RESPONSIVE_DESIGN.md)
- [PRODUCT_REQUIREMENTS.md](../01-product/PRODUCT_REQUIREMENTS.md)
- [PLATFORM_WORKFLOWS_AND_FEATURE_BEHAVIOUR.md](../01-product/PLATFORM_WORKFLOWS_AND_FEATURE_BEHAVIOUR.md)

### 7. Features to Implement
- `PUB-01`–`PUB-04`: Public Home, Features, Solutions, Learning Resources (clearly marking future modules as upcoming/roadmap without fake live demos).
- App Shell (`AppSidebar`, `TopNav`, responsive mobile drawer).
- Initial `Overview` page structure (`/app/overview`) with real user counts (`0 Projects, 0 Datasets` empty state until Phases 4–6 populate data).
- `APP-ST-01`–`APP-ST-07`: Complete **User Settings** (`/app/settings`).

### 8. Frontend Tasks
- [ ] Build shared UI primitives (`Button`, `Card`, `Modal`, `Badge`, `EmptyState`, `Skeleton`, `Toast`) in `src/components/ui/` using Lucide icons.
- [ ] Build Public Header, Public Footer (no Pricing), and pages `/`, `/features`, `/solutions`, `/resources`.
- [ ] Build Authenticated Shell (`src/app/(app)/layout.tsx`) with collapsible sidebar (`248px` / `72px`), `64px` top bar, and gradual navigation (showing `Overview`, `Projects`, `Datasets`, `User Settings` only; no unfinished V2–V7 controls).
- [ ] Implement Theme Provider applying `Light` (default), `Dark`, and `System` CSS variables from `DESIGN_SYSTEM.md` persisted via `/api/v1/users/me`.
- [ ] Build `/app/overview` skeleton + friendly empty state (`Create Project` CTA).
- [ ] Build `/app/settings` sections: Profile, Security (Change Password, Active Sessions table showing device type, browser, approx location only when reliably available, last active time, current badge, individual revoke & sign-out all others, Lost-Email Trusted-Device Email Change), Preferences (`default_page_size`, `date_format`), Theme selector, Account Deletion (identity verification + 30-day recovery modal + pending-deletion cancel banner), and Sign Out.

### 9. Backend Tasks
- [ ] Implement initial `GET /api/v1/overview` returning real counts (`0` initially for projects/datasets) and user workspace info (`domains/users/`, `domains/workspaces/`).
- [ ] Ensure `GET/PATCH /api/v1/users/me` persists `theme` (`light`, `dark`, `system`), `default_page_size`, `date_format`, and `display_name`.

### 10. Database and Storage Tasks
- No new tables needed beyond Phase 2 (`users`, `user_preferences`, `workspaces`, `audit_events`).

### 11. API Contracts
- `GET /api/v1/overview` (initial real workspace summary)
- `GET /api/v1/users/me`, `PATCH /api/v1/users/me`
- Phase 2 `/api/v1/auth/sessions*`, `/change-password`, `/recovery/trusted-device`, `/users/me/delete`, `/users/me/recover`.

### 12. Security Requirements
- Zero team, member, organization, billing, or enterprise admin settings.
- Confirm destructive actions (Account Deletion) require identity verification + explicit modal confirmation.
- Strictly escape all user-entered display names; no `dangerouslySetInnerHTML`.

### 13. Error and Loading States
- Skeleton placeholders on settings/overview load; inline validation and toast feedback on profile/theme/password saves; accessible error banners with Retry.

### 14. Responsive and Accessibility Requirements
- Verify desktop (`1280px+`), tablet (`768px–1023px` collapsed `72px` rail), and mobile (`375px` slide-out drawer with `Escape` close and `40px` touch targets).
- Verify WCAG 2.1 AA contrast in both Light and Dark themes.

### 15. Testing Requirements
- Component & E2E tests for Theme switching (`Light`/`Dark`/`System` persistence across reload).
- E2E tests for Public navigation (verifying absence of `/pricing`), Settings Profile update, Change Password, Active Sessions UI, and Account Deletion 30-day recovery UI.

### 16. Acceptance Criteria
- [ ] Public site pages render with design tokens and zero Pricing/team/billing content.
- [ ] Authenticated shell adapts cleanly across desktop/tablet/mobile and shows only implemented V1 navigation.
- [ ] All User Settings features (`APP-ST-01`–`APP-ST-07`) function end-to-end against backend APIs.

### 17. Definition of Done
All Phase 3 acceptance criteria, responsive checks, and tests pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED`.

### 18. Explicit Exclusions
- Do **not** implement Projects CRUD (Phase 4), Dataset upload/preview (Phases 5–6), or V2–V7 navigation tabs/pages.

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`

### 20. Risks and Unresolved Decisions
- **Blocked until resolved:** `DEC-006` (Dark theme color tokens).
- `DEC-007`: Overview layout defaults (reviewable during Phase 3).

**STOP CONDITION:** Stop after Phase 3 verification and report results. Do **not** start Phase 4 without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 3."`

---

## PHASE 4 — Personal Workspace and Projects

### 1. Phase Number and Title
**Phase 4 — Personal Workspace and Projects**

### 2. Version Association
`Version 1`

### 3. Purpose
Implement full Personal Workspace scoping and Project management (list, create, open, rename, edit description/objective, archive, delete with confirmation, and chronological project activity history).

### 4. Scope and Expected User-Visible Result
- Users can create projects, search/sort/filter (`active` vs `archived`), open a project workspace (`/app/projects/[projectId]`), edit name/description/objective, view chronological activity history, and delete a project with a clear impact confirmation modal.
- Overview updates live project counts and quick actions.

### 5. Prerequisites
- **Phase 3** `COMPLETED`.

### 6. Required Documentation to Read
- [PRODUCT_REQUIREMENTS.md](../01-product/PRODUCT_REQUIREMENTS.md) (§3.2)
- [PLATFORM_WORKFLOWS_AND_FEATURE_BEHAVIOUR.md](../01-product/PLATFORM_WORKFLOWS_AND_FEATURE_BEHAVIOUR.md) (§4.2)
- [DATABASE_DESIGN.md](../04-database-and-data/DATABASE_DESIGN.md) (`workspaces`, `projects`, `audit_events`)
- [AUTHORIZATION_DESIGN.md](../05-security/AUTHORIZATION_DESIGN.md)
- [API_DESIGN.md](../03-architecture/API_DESIGN.md) (§2.2)

### 7. Features to Implement
- `APP-PR-01` Create Project (name, description, objective)
- `APP-PR-02` Rename & Edit Project
- `APP-PR-03` Archive & Delete Project (with confirmation modal)
- `APP-PR-04` Project workspace container (showing Datasets tab + future-ready structure without unfinished fake tabs)
- `APP-PR-05` Chronological Project History

### 8. Frontend Tasks
- [ ] Build `/app/projects` page with search, sort, `Active` / `Archived` filter, card/table view (`DEC-007`), and empty state (`Create your first project`).
- [ ] Build Create/Edit Project modal with client validation (`name` 1–160 chars).
- [ ] Build `/app/projects/[projectId]` detail page displaying header, metadata, Datasets placeholder/link (populated in Phases 5–6), and Project Activity History tab.
- [ ] Build Destructive Delete Project modal naming the project and summarizing child resource impact.
- [ ] Update Top Bar Project context selector and Overview project counts.

### 9. Backend Tasks
- [ ] Implement `domains/projects/` (`router.py`, `schemas.py`, `service.py`, `repository.py`, `models.py`).
- [ ] Enforce `workspace_id == current_workspace.id` in every repository query (`ADR-006`).
- [ ] Record project creation, updates, archiving, and deletion in `audit_events` and serve `GET /api/v1/projects/{project_id}/history`.
- [ ] Update `GET /api/v1/overview` to return real project counts and recent projects.

### 10. Database and Storage Tasks
- [ ] Create Alembic migration 2 for `public.projects` with index `(workspace_id, status, updated_at DESC)` and RLS policy (`DEC-005`).

### 11. API Contracts
- `GET /api/v1/projects?status=active|archived&search=...`
- `POST /api/v1/projects` (`201 Created`)
- `GET /api/v1/projects/{project_id}`
- `PATCH /api/v1/projects/{project_id}`
- `DELETE /api/v1/projects/{project_id}`
- `GET /api/v1/projects/{project_id}/history`

### 12. Security Requirements
- Derive `workspace_id` exclusively from server-side `current_workspace`; never trust client `workspace_id`.
- Cross-user `project_id` access returns `404 Not Found` (zero ID existence leakage).

### 13. Error and Loading States
- Skeleton cards on project list load; empty state when 0 projects or 0 search matches; inline form errors (`422`); retry on network error.

### 14. Responsive and Accessibility Requirements
- 1-column mobile, 2–3 column desktop project grid; keyboard-accessible modals (`Escape` closes); focus management after create/delete.

### 15. Testing Requirements
- `pytest` integration tests for Project CRUD, archiving, history logging, and Overview count accuracy.
- Cross-user IDOR tests verifying User B gets `404` on User A's `GET/PATCH/DELETE /projects/{id}` and `/history`.
- Playwright E2E test: Sign in → Create project → Rename → Archive → Delete with confirmation.

### 16. Acceptance Criteria
- [ ] User can create, open, rename, update description/objective, archive, delete (with confirmation), and inspect history for projects.
- [ ] Overview displays real project counts.
- [ ] Cross-user IDOR tests pass 100%.

### 17. Definition of Done
All Phase 4 tests and acceptance criteria pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED`.

### 18. Explicit Exclusions
- Do **not** implement dataset file upload/storage (Phase 5) or dataset preview/management (Phase 6).

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`

### 20. Risks and Unresolved Decisions
- `DEC-007` (layout defaults — minor UX choice, non-blocking).

**STOP CONDITION:** Stop after Phase 4 verification and report results. Do **not** start Phase 5 without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 4."`

---

## PHASE 5 — Dataset Storage and Upload

### 1. Phase Number and Title
**Phase 5 — Dataset Storage and Upload**

### 2. Version Association
`Version 1`

### 3. Purpose
Implement secure multi-format dataset ingestion (CSV, XLSX, JSON), storage abstraction (`StorageAdapter`), immutable original file preservation, `dataset_versions` (`v1`), atomic derived Parquet snapshots (`ADR-003`), and job tracking (`analysis_jobs`).

### 4. Scope and Expected User-Visible Result
- Inside a project or Datasets upload drawer, users can upload `.csv`, `.xlsx` (with sheet selection when multiple non-empty sheets exist), and `.json` files up to `50 MB`.
- Users see upload progress, canonical processing statuses (`uploaded` → `queued` → `processing` → `ready` or `failed`), ingestion warnings (e.g., fallback encoding or Excel uncached formulas), and clear plain-English errors on invalid/corrupt/oversized files.

### 5. Prerequisites
- **Phase 4** `COMPLETED`.
- Owner approval of `DEC-008` (`ADR-003`: derived Parquet snapshots, `StorageAdapter`, and provisional `50 MB` / `1M` rows / `500` columns upload limits).

### 6. Required Documentation to Read
- [DATA_INGESTION.md](../04-database-and-data/DATA_INGESTION.md)
- [DATA_PROCESSING.md](../04-database-and-data/DATA_PROCESSING.md)
- [DATA_VERSIONING.md](../04-database-and-data/DATA_VERSIONING.md)
- [DATABASE_DESIGN.md](../04-database-and-data/DATABASE_DESIGN.md) (`stored_files`, `datasets`, `dataset_versions`, `dataset_columns`, `analysis_jobs`)
- [ARCHITECTURE_DECISIONS.md](../03-architecture/ARCHITECTURE_DECISIONS.md) (`ADR-003`, `ADR-005`)

### 7. Features to Implement
- `APP-DS-01` Multi-Format Upload (`.csv`, `.xlsx`, `.json`; `.xls` `DEFERRED`)
- `APP-DS-03` Schema & Type Detection (`dataset_columns` + `sql_identifier` disambiguation)
- `APP-DS-05` Immutable Original File Preservation (`stored_files` + SHA-256)
- `APP-DS-06` Initial `v1` Dataset Version (`dataset_versions` + `ingestion_metadata`)
- `APP-DS-10` Canonical Upload & Processing Statuses + `analysis_jobs` polling (`GET /api/v1/jobs/{job_id}`)

### 8. Frontend Tasks
- [ ] Build Drag-and-Drop Dataset Upload modal/drawer accepting `.csv`, `.xlsx`, `.json` with `50 MB` limit indicator and XLSX sheet-selection prompt when multiple non-empty sheets exist.
- [ ] Display upload progress bar and real-time job status polling (`1.5–2s`) mapping canonical statuses (`uploaded`, `queued`, `processing`, `ready`, `failed`) to friendly badges (`icon + text`).
- [ ] Render non-blocking ingestion warnings (e.g., fallback encoding, duplicate checksum notice, uncached Excel formulas) and clear actionable inline errors.

### 9. Backend Tasks
- [ ] Implement `app/core/storage.py` (`StorageAdapter` protocol + `LocalStorageAdapter` for `./storage`, using `pathlib` safely on native Windows, structured cleanly for future S3 adapter).
- [ ] Implement streaming upload endpoint (`POST /api/v1/projects/{project_id}/datasets/upload`) enforcing `50 MB` byte limit during stream, SHA-256 checksum, content validation (ignoring browser MIME), `.xlsx` ZIP-bomb & XXE guards, and JSON nesting depth cap (`10` levels).
- [ ] Implement queue-agnostic `IngestionJobDispatcher` (`ADR-005` — no Redis/Celery required yet; local async/background task runner updating `analysis_jobs`).
- [ ] Implement Write-Validate-Publish worker pipeline: stream parse → normalize headers & unique `sql_identifier`s → conservative type inference (`integer`, `float`, `string`, `boolean`, `date`, `datetime`, preserving leading-zero identifiers & ambiguous dates as `string`) → write atomic ZSTD Parquet via `pyarrow` → profile `null_count`, `distinct_count`, bounded `sample_values` → commit `dataset_versions`, `dataset_columns`, and set `datasets.status = 'ready'`.
- [ ] Implement failure cleanup (`finally` + startup/periodic orphan temp-dir sweeper using Windows-safe temp paths and atomic file replacement).

### 10. Database and Storage Tasks
- [ ] Create Alembic migration 3 for `stored_files`, `datasets`, `dataset_versions` (with `ingestion_metadata` JSONB), `dataset_columns`, and `analysis_jobs` + RLS policies (`DEC-005`).
- [ ] Ensure non-guessable storage keys (`workspaces/{workspace_id}/files/{uuid}`) and private storage access only.

### 11. API Contracts
- `POST /api/v1/projects/{project_id}/datasets/upload` (`multipart/form-data`, returns `202 Accepted` with `dataset_id`, `job_id`, `status`)
- `GET /api/v1/jobs/{job_id}` (returns canonical `status`, `progress`, `error_code`, `error_message`)

### 12. Security Requirements
- Ignore client `Content-Type`; block renamed executables, encrypted `.xlsx`, ZIP bombs, XXE, and deeply nested JSON.
- Never log `sample_values` or raw dataset rows.
- Verify `project_id` belongs to `current_workspace` before storing any bytes.

### 13. Error and Loading States
- Upload progress %; processing spinner/progress; specific safe error messages for every failure mode in `DATA_INGESTION.md` §5; clean retry flow.

### 14. Responsive and Accessibility Requirements
- Accessible file input / dropzone with keyboard focus, ARIA live region announcing upload/job completion or failure.

### 15. Testing Requirements
- Synthetic fixtures for CSV (UTF-8, BOM, semicolon, quoted newlines, fallback `latin-1`), XLSX (multi-sheet, formulas), JSON (array & NDJSON, inconsistent keys).
- Security tests: oversized file (`> 50 MB`), `.exe` renamed `.csv`, `.xlsx` ZIP bomb, encrypted `.xlsx`, malformed JSON, nesting depth `> 10` all fail safely without crashing worker or leaving orphan files.
- Verify SHA-256 original file immutability and cross-user upload IDOR rejection (`404`).

### 16. Acceptance Criteria
- [ ] Valid CSV, XLSX, and JSON files upload, process through canonical statuses to `ready`, and materialize immutable originals + valid Parquet `v1` snapshots.
- [ ] Invalid/malicious fixtures fail cleanly with understandable messages and zero orphan files.
- [ ] Original uploaded file bytes and SHA-256 remain completely unchanged.

### 17. Definition of Done
All Phase 5 tests and acceptance criteria pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED`.

### 18. Explicit Exclusions
- Do **not** implement paginated dataset preview, rename, download, delete (Phase 6), Redis/Celery (`ADR-005`), `.xls` (`DEFERRED`), or V2 cleaning.

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`, `DATA_INGESTION.md` / `DATABASE_DESIGN.md` (if any field adjusted).

### 20. Risks and Unresolved Decisions
- **Blocked until resolved:** `DEC-008` (`ADR-003` Parquet & limits).
- Risk: Memory spikes on wide/large uploads if streaming chunking is bypassed.

**STOP CONDITION:** Stop after Phase 5 verification and report results. Do **not** start Phase 6 without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 5."`

---

## PHASE 6 — Dataset Management and Preview

### 1. Phase Number and Title
**Phase 6 — Dataset Management and Preview**

### 2. Version Association
`Version 1`

### 3. Purpose
Deliver the complete Version 1 Datasets experience: listing, search/filtering, schema & basic profiling inspection, server-side paginated data preview, renaming datasets, downloading untouched originals, and deleting datasets cleanly.

### 4. Scope and Expected User-Visible Result
- Users can browse all datasets (`/app/datasets` and inside `/app/projects/[id]`), search/filter by name/format/status, and open `/app/datasets/[datasetId]`.
- Users can inspect row/column counts, column types, null counts, sample values, and paginate smoothly across `100,000+` row datasets (`25 / 50 / 100` rows per page) with explicit `null` styling.
- Users can rename a dataset, download the untouched original file, and delete a dataset (with confirmation modal and storage cleanup).

### 5. Prerequisites
- **Phase 5** `COMPLETED`.

### 6. Required Documentation to Read
- [PRODUCT_REQUIREMENTS.md](../01-product/PRODUCT_REQUIREMENTS.md) (§3.3)
- [UI_UX_SPECIFICATIONS.md](../02-design/UI_UX_SPECIFICATIONS.md) (§2.5)
- [DATA_PROCESSING.md](../04-database-and-data/DATA_PROCESSING.md) (§1 & §4)
- [DATA_LIFECYCLE.md](../04-database-and-data/DATA_LIFECYCLE.md)
- [API_DESIGN.md](../03-architecture/API_DESIGN.md) (§2.3, §3.1, §3.2)

### 7. Features to Implement
- `APP-DS-02` Paginated Preview (server-side bounded Parquet row-group slicing / keyset pagination)
- `APP-DS-04` Search & Organize Datasets
- `APP-DS-07` Rename Dataset
- `APP-DS-08` Download Original File (authenticated stream, untouched bytes)
- `APP-DS-09` Delete Dataset (confirmation modal + metadata cascade + storage blob cleanup)

### 8. Frontend Tasks
- [ ] Build `/app/datasets` list page with search, format/status filters, status badges, and empty state (`Upload CSV, Excel, or JSON`).
- [ ] Build `/app/datasets/[datasetId]` detail page: header (name, rename inline/modal, format badge, version selector `v1 (Original)`, row/column count, `Download Original`, `Delete`), **Schema Tab** (column name, type pill in `JetBrains Mono`, null count & %, sample values), and **Data Preview Tab** (`25 / 50 / 100` page size, sticky header, `tabular-nums`, muted italic `null` indicator, horizontal scroll).
- [ ] Build Delete Dataset confirmation modal summarizing impact on versions/files.

### 9. Backend Tasks
- [ ] Implement `GET /api/v1/projects/{project_id}/datasets` and workspace-wide `GET /api/v1/datasets` (search/filter/pagination).
- [ ] Implement `GET /api/v1/datasets/{dataset_id}`, `PATCH /api/v1/datasets/{dataset_id}` (rename, 1–160 chars), and `DELETE /api/v1/datasets/{dataset_id}` (delete DB records + delete associated `stored_files` blobs safely).
- [ ] Implement `GET /api/v1/datasets/{dataset_id}/versions/{version_id}/schema` and `/preview` using bounded Parquet reads (`pyarrow` / DuckDB row-group slicing + deterministic cursor/keyset pagination, truncating ultra-long preview cells `> 500` chars).
- [ ] Implement `GET /api/v1/datasets/{dataset_id}/download` streaming the immutable original file (`original_file_id`) with `Content-Disposition: attachment`, `X-Content-Type-Options: nosniff`, `Cache-Control: private, no-store`.
- [ ] Update `datasets.last_opened_at` on detail/preview access for Overview's "Recently Opened Datasets".

### 10. Database and Storage Tasks
- Verify cascade deletion of `dataset_versions`, `dataset_columns`, and cleanup of `stored_files` records and files on disk/storage without leaving orphan blobs.

### 11. API Contracts
- `GET /api/v1/projects/{project_id}/datasets`, `GET /api/v1/datasets`
- `GET /api/v1/datasets/{dataset_id}`, `PATCH /api/v1/datasets/{dataset_id}`, `DELETE /api/v1/datasets/{dataset_id}`
- `GET /api/v1/datasets/{dataset_id}/download`
- `GET /api/v1/datasets/{dataset_id}/versions/{version_id}/schema`
- `GET /api/v1/datasets/{dataset_id}/versions/{version_id}/preview`

### 12. Security Requirements
- Never expose `/storage/...` statically; all downloads & previews verify `workspace_id == current_workspace.id`.
- Sanitize `Content-Disposition` filename.
- Neutralize formula triggers only on *exported* files (`V2+`/`V4`), **never** altering original uploaded file bytes on `GET /download`.

### 13. Error and Loading States
- Table skeleton on preview/page change; explicit message when dataset is still `processing` or `failed` (cannot preview until `ready`); `404` error state for deleted/missing dataset.

### 14. Responsive and Accessibility Requirements
- `overflow-x-auto` table wrapper (no page-level horizontal overflow); responsive 2-row mobile pagination bar; accessible table headers and aria-labels.

### 15. Testing Requirements
- `pytest` integration tests for list/search, rename (`422` on blank/`> 160` chars), original download byte-for-byte SHA-256 verification, delete cascade + storage blob removal, and cross-user IDOR (`404`).
- Performance test: `GET /preview` on a `250,000`-row synthetic dataset responds in `< 500 ms` (`TESTING_STRATEGY.md` §2.8).
- Playwright E2E test: Upload → Wait `ready` → Inspect schema & paginate preview → Rename → Download original → Delete.

### 16. Acceptance Criteria
- [ ] Dataset list, details, row/column counts, schema, paginated preview, rename, original download, and delete all work end-to-end.
- [ ] `100,000+` row preview performs smoothly without freezing browser or loading entire file into DOM.
- [ ] Cross-user IDOR and original immutability tests pass.

### 17. Definition of Done
All Phase 6 tests and acceptance criteria pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED`.

### 18. Explicit Exclusions
- Do **not** implement Data Cleaning (Phase 8), SQL Lab (Phase 9), or V3–V7 features.

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`

### 20. Risks and Unresolved Decisions
- `DEC-009` (keyset pagination & preview cell truncation limits).

**STOP CONDITION:** Stop after Phase 6 verification and report results. Do **not** start Phase 7 without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 6."`

---

## PHASE 7 — Version 1 Integration, Security and Release Readiness

### 1. Phase Number and Title
**Phase 7 — Version 1 Integration, Security and Release Readiness**

### 2. Version Association
`Version 1 (Release Gate)`

### 3. Purpose
Complete the Overview metrics/recent activity feed, unify frontend/FastAPI/Supabase/storage workflows, execute a comprehensive security, error-handling, responsive, and performance review, fix all critical/high defects, and certify Version 1 release readiness.

### 4. Scope and Expected User-Visible Result
- `/app/overview` displays live real database counts (total projects, total datasets, datasets ready), recently opened datasets, recent activities (`audit_events`), basic data quality summary (ready vs. missing-value/failed warnings), and quick actions (`New Project`, `Upload Dataset`).
- Every Version 1 user journey works end-to-end without console errors, broken states, or security leaks.

### 5. Prerequisites
- **Phases 1–6** `COMPLETED`.
- Owner approvals resolved for staging/launch items if targeting staging: `DEC-010` (email provider), `DEC-011` (product name/domain), `DEC-016` (staging compute/S3 vendor), and `DEC-017` (post-30-day account deletion purge & retry design).

### 6. Required Documentation to Read
- [ACCEPTANCE_CRITERIA.md](./ACCEPTANCE_CRITERIA.md) (Phase 1 + Version 1 sections)
- [TESTING_STRATEGY.md](./TESTING_STRATEGY.md)
- [SECURITY_REQUIREMENTS.md](../05-security/SECURITY_REQUIREMENTS.md)
- [MONITORING_AND_LOGGING.md](../08-infrastructure/MONITORING_AND_LOGGING.md)
- [RELEASE_PLAN.md](../01-product/RELEASE_PLAN.md) (§4 Release Readiness Rules)

### 7. Features to Implement
- `APP-OV-01`–`APP-OV-05` Complete Overview metrics, recently opened datasets, recent activities, quick actions, and basic data quality summary.
- S3-compatible `StorageAdapter` implementation (if `DEC-016` staging S3 vendor selected; local storage continues working in dev).
- Post-30-day scheduled account deletion purge job (`DEC-017`) and production email provider adapter (`DEC-010`).
- Full Version 1 E2E test suite, security audit, and release checklist.

### 8. Frontend Tasks
- [ ] Complete `/app/overview` cards consuming live `GET /api/v1/overview` data (zero fabricated numbers).
- [ ] Audit all Version 1 screens (`Public`, `Auth`, `Overview`, `Projects`, `Datasets`, `User Settings`) for loading, empty, success, and error states.
- [ ] Verify Light, Dark, and System themes across every Version 1 page and modal.
- [ ] Verify no V2–V7 placeholder pages or misleading active navigation links exist.

### 9. Backend Tasks
- [ ] Complete `GET /api/v1/overview` aggregating real counts, `datasets.last_opened_at` recents, quality summary (datasets with missing values / `failed` status), and `audit_events` recent activity.
- [ ] Implement `S3StorageAdapter` (if staging S3 enabled) + post-30-day account purge worker/command (`DEC-017`) + transactional email adapter (`DEC-010`).
- [ ] Verify structured JSON logging redacts all secrets, tokens, passwords, and dataset rows across all endpoints.

### 10. Database and Storage Tasks
- [ ] Verify all Alembic migrations upgrade/downgrade cleanly from scratch on a clean Supabase PostgreSQL database.
- [ ] Verify Supabase RLS policies (`DEC-005`) and orphan storage cleanup checks.

### 11. API Contracts
- `GET /api/v1/overview` returning `project_count`, `dataset_count`, `ready_dataset_count`, `warning_dataset_count`, `recent_projects`, `recent_datasets`, `recent_activities`.

### 12. Security Requirements
- Full OWASP & IDOR verification across every Version 1 endpoint.
- Verify HTTP security headers (`CSP`, `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`), CSRF/Origin checks, rate limiting (`429`), and neutral recovery messages.

### 13. Error and Loading States
- Simulate DB/storage outage and confirm structured JSON error envelope (`request_id`, zero stack traces) and user-friendly retry UI.

### 14. Responsive and Accessibility Requirements
- Full browser verification at `375px` (mobile), `768px` (tablet), and `1280px+` (desktop); keyboard-only navigation pass across all V1 flows.

### 15. Testing Requirements
- Run complete `pytest` unit + integration + IDOR + security suite.
- Run Vitest component suite + Playwright full Version 1 E2E suite (Sign up → Settings/Theme → Create project → Upload CSV/XLSX/JSON → Preview → Rename → Download → Delete → Password change & session revocation → Account deletion & recovery).
- Fix all critical and high-priority defects before marking complete.

### 16. Acceptance Criteria
- [ ] Every item under **Version 1** in [ACCEPTANCE_CRITERIA.md](./ACCEPTANCE_CRITERIA.md) passes 100%.
- [ ] Zero critical or high-priority security, functional, or accessibility defects remain.
- [ ] Version 1 Release Checklist signed off.

### 17. Definition of Done
All Version 1 acceptance criteria and full test suites pass after the final fix; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED` for Phase 7.

### 18. Explicit Exclusions
- Do **not** implement Data Cleaning (Phase 8), SQL Lab (Phase 9), or V3–V7 features.

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`, `README.md`, `PROJECT_CONTEXT.md` (reflect V1 completion if reached).

### 20. Risks and Unresolved Decisions
- Staging/production readiness depends on `DEC-010`, `DEC-011`, `DEC-016`, `DEC-017`.

**STOP CONDITION:** Stop after Phase 7 Version 1 release verification and report results. Do **not** start Phase 8 (Version 2) without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 7."`

---

## PHASE 8 — Version 2: Data Cleaning

### 1. Phase Number and Title
**Phase 8 — Version 2: Data Cleaning**

### 2. Version Association
`Version 2`

### 3. Purpose
Implement the non-destructive Data Cleaning interface and engine supporting all seven approved Version 2 operations, before/after preview, apply/cancel, derived `dataset_versions` (`v2`, `v3`), and undo/redo.

### 4. Scope and Expected User-Visible Result
- Navigation introduces **Data Preparation → Data Cleaning** (`/app/cleaning`).
- Users select a `ready` dataset version, inspect quality alerts (nulls, duplicates, type hints), configure any of the 7 essential operations, preview exact impact counts and up to 20 sample before/after rows, apply (creating `v2`) or cancel, and use Undo/Redo without modifying original `v1`.

### 5. Prerequisites
- **Phase 7** (`Version 1`) `COMPLETED`.
- Owner decision on `DEC-013` (`ADR-005` Celery vs. ARQ) if durable async queue is adopted for large cleaning commits.

### 6. Required Documentation to Read
- [DATA_CLEANING_ENGINE.md](../06-analytics/DATA_CLEANING_ENGINE.md)
- [DATA_VERSIONING.md](../04-database-and-data/DATA_VERSIONING.md)
- [DATA_PROCESSING.md](../04-database-and-data/DATA_PROCESSING.md)
- [DATABASE_DESIGN.md](../04-database-and-data/DATABASE_DESIGN.md) (`dataset_versions`, `cleaning_operations`)
- [UI_UX_SPECIFICATIONS.md](../02-design/UI_UX_SPECIFICATIONS.md) (§2.6)
- [API_DESIGN.md](../03-architecture/API_DESIGN.md) (§2.4)

### 7. Features to Implement
- `APP-CL-01` Handle Missing Values (`drop_rows`, `drop_column`, `fill_mean`, `fill_median`, `fill_mode`, `fill_constant`, `forward_fill`)
- `APP-CL-02` Remove Duplicate Rows (exact or subset of columns, `keep: first|last`)
- `APP-CL-03` Change Column Data Types (`integer`, `float`, `string`, `boolean`, `date`, `datetime` with `fail` vs `coerce_null` & parse-error count)
- `APP-CL-04` Rename Columns (collision-free validation + `sql_identifier` update)
- `APP-CL-05` Remove Unwanted Columns (ensure >= 1 column remains)
- `APP-CL-06` Filter Rows (`keep` | `remove` beginner-friendly predicates)
- `APP-CL-07` Clean Text Values (`trim`, `collapse_spaces`, `lowercase`, `uppercase`, `titlecase`)
- `APP-CL-08` Before-and-After Preview
- `APP-CL-09` Apply, Cancel & Undo/Redo + Transformation History

### 8. Frontend Tasks
- [ ] Add **Data Cleaning** link to sidebar under **Data Preparation** (`Version 2` gradual navigation).
- [ ] Build `/app/cleaning` workspace: dataset/version selector, quality alerts panel, guided 7-operation builder, Before vs. After diff preview pane (`rows_before`, `rows_after`, `nulls_filled`, `parse_failures`, 20-row sample diff), `Apply`, `Cancel` / `Reset Draft`, `Undo`, `Redo`, and Cleaning History drawer.
- [ ] Add plain-English destructive warnings (e.g., dropping rows/columns or coercing unparseable values to null).

### 9. Backend Tasks
- [ ] Implement `domains/cleaning/` (`router.py`, `schemas.py`, `service.py`, `engine.py`, `repository.py`).
- [ ] Build preview runner (`POST /cleaning/preview`) operating on bounded slice/fast counts (`< 1 s` target) without mutating storage.
- [ ] Build apply runner (`POST /cleaning/apply`) running deterministic Pandas/PyArrow transforms on the full Parquet snapshot, atomically writing a new `v(N+1)` Parquet file, recomputing `dataset_columns`, recording `cleaning_operations`, and truncating any superseded `is_undone` branch.
- [ ] Build Undo/Redo (`POST /cleaning/undo`, `/redo`) toggling `is_undone` and updating `datasets.active_version_id` (never undoing below `v1`).

### 10. Database and Storage Tasks
- [ ] Create Alembic migration 4 for `public.cleaning_operations` + RLS policies (`DEC-005`).

### 11. API Contracts
- `POST /api/v1/datasets/{dataset_id}/versions/{version_id}/cleaning/preview`
- `POST /api/v1/datasets/{dataset_id}/versions/{version_id}/cleaning/apply`
- `POST /api/v1/datasets/{dataset_id}/cleaning/undo`
- `POST /api/v1/datasets/{dataset_id}/cleaning/redo`
- `GET /api/v1/datasets/{dataset_id}/cleaning/history`

### 12. Security Requirements
- Enforce `workspace_id` ownership on every dataset, version, and cleaning endpoint (`ADR-006`).
- Never mutate `v1` original file or `v1` `stored_files` record.
- Validate column names and operation enums strictly via Pydantic.

### 13. Error and Loading States
- Preview loading indicator; job progress state if apply runs async; clear validation errors (e.g., `fill_mean` on string column, duplicate rename target, dropping last remaining column).

### 14. Responsive and Accessibility Requirements
- Responsive side-by-side or stacked Before/After diff on tablet/mobile; keyboard-accessible operation forms.

### 15. Testing Requirements
- `pytest` unit tests for all 7 operations, parse-error counts, preview/apply consistency, and `v1` immutability.
- Integration tests for Undo/Redo chain (`v1 -> v2 -> v3 -> undo -> v2 -> redo -> v3 -> new v4 truncates v3`) and cross-user IDOR (`404`).
- Playwright E2E test: Select dataset → Preview type cast & missing fill → Apply (`v2`) → Undo (`v1`) → Redo (`v2`).

### 16. Acceptance Criteria
- [ ] All 7 essential Version 2 cleaning operations work with before/after preview, apply/cancel, and undo/redo.
- [ ] Original `v1` file and SHA-256 remain completely unchanged.
- [ ] All tests pass.

### 17. Definition of Done
All Phase 8 tests and acceptance criteria pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED`.

### 18. Explicit Exclusions
- Do **not** implement advanced cleaning (`handle_outliers`, `split_column`, `merge_columns` — `DEFERRED`), SQL Lab (Phase 9), or V3–V7 features.

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`

### 20. Risks and Unresolved Decisions
- `DEC-013`: Evaluate Celery vs. ARQ (or PostgreSQL `SKIP LOCKED` / subprocess workers) if large cleaning jobs require durable queue workers, factoring in native Windows compatibility (e.g., Celery `prefork` does not run natively on Windows without `--pool=solo`/`threads`).

**STOP CONDITION:** Stop after Phase 8 verification and report results. Do **not** start Phase 9 without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 8."`

---

## PHASE 9 — Version 2: SQL Lab

### 1. Phase Number and Title
**Phase 9 — Version 2: SQL Lab**

### 2. Version Association
`Version 2`

### 3. Purpose
Implement **SQL Lab** with a schema explorer, `JetBrains Mono` SQL editor, strict `sqlglot` AST validation, isolated DuckDB worker/subprocess execution (`ADR-004`), paginated results, query history, saved queries, cancellation, and safe CSV export.

### 4. Scope and Expected User-Visible Result
- Navigation introduces **Data Preparation → SQL Lab** (`/app/sql-lab`).
- Users browse authorized project datasets/versions & columns in the left explorer, write `SELECT` / `WITH` SQL queries, run them (`Ctrl/Cmd + Enter`), inspect paginated results + execution time (`ms`) + row count, cancel long-running queries, view Query History, save/reopen Named Queries, and export results to CSV (with formula-injection protection).

### 5. Prerequisites
- **Phase 8** `COMPLETED`.
- Owner approvals resolved for `DEC-014` (`ADR-004` isolated DuckDB execution, **stronger OS/container isolation mechanism approved for native Windows vs. Linux container execution**, provisional `30s` / `512 MB` / `10k` row limits, `EXPLAIN` deferral) and `DEC-015` (`ADR-007` CodeMirror 6 selection).
- **Native Windows Isolation Gate (`BLOCKED` until approved):** Bare Python virtual-environment subprocesses on native Windows cannot natively enforce full OS/container read-only filesystem mounts and kernel-level outbound network isolation required by `ADR-004` / `SQL_ENGINE_DESIGN.md` §2.3. Phase 9 must remain `BLOCKED` until the project owner approves either an equivalent Windows OS sandbox (e.g., Windows AppContainer / Restricted Token + firewall rules) or running the isolated DuckDB worker in an approved Linux/container staging environment.

### 6. Required Documentation to Read
- [SQL_ENGINE_DESIGN.md](../04-database-and-data/SQL_ENGINE_DESIGN.md)
- [ARCHITECTURE_DECISIONS.md](../03-architecture/ARCHITECTURE_DECISIONS.md) (`ADR-004`, `ADR-007`)
- [DATABASE_DESIGN.md](../04-database-and-data/DATABASE_DESIGN.md) (`saved_queries`, `query_runs`)
- [DATA_INGESTION.md](../04-database-and-data/DATA_INGESTION.md) (Formula-injection protection)
- [UI_UX_SPECIFICATIONS.md](../02-design/UI_UX_SPECIFICATIONS.md) (§2.7)
- [API_DESIGN.md](../03-architecture/API_DESIGN.md) (§2.5)

### 7. Features to Implement
- `APP-SQ-01` SQL Editor + Schema Explorer (`CodeMirror 6` per `DEC-015` + `JetBrains Mono`)
- `APP-SQ-02` Read-Only Isolated DuckDB Execution (`SELECT` / `WITH`, AST allowlist, OS/subprocess isolation)
- `APP-SQ-03` Paginated Results Table, Duration, Row Count & Safe Errors
- `APP-SQ-04` Query History (`query_runs`) + Query Cancellation
- `APP-SQ-05` Saved Queries (`saved_queries`)
- `APP-SQ-06` Streaming CSV Export (with formula-injection neutralization)

### 8. Frontend Tasks
- [ ] Add **SQL Lab** link to sidebar under **Data Preparation** (and `Open SQL Lab` quick action on Overview).
- [ ] Install approved SQL editor (`CodeMirror 6` per `DEC-015`) and build 3-zone `/app/sql-lab` workspace: schema explorer (`260px` left / accordion on tablet-mobile), `JetBrains Mono` editor (`Run Query`, `Cancel`, `Save Query`, `Format`, timeout/row limit indicator), and output tabs (`Results`, `Query History`, `Saved Queries`).
- [ ] Render truncated-result banner when `> 10,000` rows capped and plain-English SQL errors.

### 9. Backend Tasks
- [ ] Implement `domains/queries/` (`router.py`, `schemas.py`, `validator.py`, `executor.py`, `service.py`, `repository.py`).
- [ ] Implement `sqlglot` (DuckDB dialect) AST validator: allow single `SELECT` / `WITH ... SELECT` only; keep `EXPLAIN` `DEFERRED`; enforce explicit function allowlist; block DDL/DML, multi-statement queries, `read_csv`/`read_parquet`/`read_json`/`glob`/`httpfs`, `COPY`, `ATTACH`, `PRAGMA`, `SET`, `CREATE SECRET`, and unowned tables (handling CTEs & aliases).
- [ ] Implement isolated DuckDB worker/subprocess runner: resolve authorized project Parquet files server-side, bind read-only views, execute `SET enable_external_access = false; SET lock_configuration = true; SET memory_limit = '512MB'; SET threads = 2;`, fetch bounded batches (`<= 10,000` rows), enforce `30s` wall-clock timeout with entire process-tree termination (Windows Job Objects / `TerminateJobObject` on Windows; process-group `SIGKILL` on Linux) & scratch-dir cleanup, and support cancellation.
- [ ] Implement `saved_queries` CRUD, `query_runs` history, safe DuckDB error translation, and streaming CSV export with formula-injection neutralization (`=`, `+`, `-`, `@`, `\t`, `\r` including after leading whitespace on text cells, preserving negative numbers).

### 10. Database and Storage Tasks
- [ ] Create Alembic migration 5 for `public.saved_queries` and `public.query_runs` (`status IN ('queued','running','succeeded','failed','timeout','cancelled')`) + RLS policies (`DEC-005`).

### 11. API Contracts
- `POST /api/v1/projects/{project_id}/queries/execute`
- `POST /api/v1/query-runs/{run_id}/cancel` (for cancellation)
- `GET /api/v1/projects/{project_id}/queries/history`
- `GET/POST /api/v1/projects/{project_id}/queries/saved`, `PATCH/DELETE /api/v1/queries/saved/{query_id}`
- `GET /api/v1/query-runs/{run_id}/export`

### 12. Security Requirements
- **Zero** unrestricted DuckDB execution in the FastAPI request process.
- OS/container isolation around query subprocess (read-only authorized dataset paths + `0700` scratch dir, no outbound network, no secrets in env).
- Never log raw SQL query text or query result values into general server logs (`SQL_ENGINE_DESIGN.md` §3.2).
- Repeat ownership checks on `query_runs` retrieval and CSV exports.

### 13. Error and Loading States
- Running timer + Cancel button; empty state for 0 rows returned vs. no saved queries; plain-English syntax/column/timeout/disallowed-SQL errors.

### 14. Responsive and Accessibility Requirements
- Schema explorer collapses into drawer/accordion below `1024px`; horizontal scroll table with keyboard-navigable tabs.

### 15. Testing Requirements
- Security tests: `; DROP TABLE`, `INSERT`, `COPY`, `ATTACH`, `PRAGMA`, `EXPLAIN`, `read_csv('/etc/passwd')`, `httpfs`, cross-project/cross-user table access all rejected before execution.
- Timeout & concurrency test: synthetic cross-join terminates cleanly at `30s`, logs `timeout`, cleans scratch dir, and does not block `/health/live` or other requests.
- Formula-injection CSV export test (`" =CMD..."`, `"\t+1..."` neutralized; `-42.50` numeric preserved).
- Playwright E2E test: Open SQL Lab → Run `SELECT` → Save query → Check History → Export CSV.

### 16. Acceptance Criteria
- [ ] Valid `SELECT`/`WITH` queries run in isolated DuckDB contexts with paginated results, history, saved queries, cancellation, and safe CSV export.
- [ ] Non-read-only SQL, unauthorized tables, and file/network probes are blocked 100%.
- [ ] Timeouts terminate cleanly without crashing or blocking the API.

### 17. Definition of Done
All Phase 9 tests and acceptance criteria pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED`.

### 18. Explicit Exclusions
- Do **not** implement EDA (Phase 10), Visualization Studio (Phase 11), `EXPLAIN` (`DEFERRED` unless sanitized & approved), or V4–V7 features.

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`, `API_DESIGN.md` (if cancel route added), `SQL_ENGINE_DESIGN.md` (if provisional `30s`/`512 MB` limits tuned during testing).

### 20. Risks and Unresolved Decisions
- **Blocked until resolved:** `DEC-014` (`ADR-004` — including owner approval of the OS/container isolation mechanism for native Windows vs. Linux container workers) and `DEC-015` (`ADR-007`).
- Risk: Subprocess OS sandboxing configuration differences between native Windows local dev (lacking Docker/WSL2 Linux namespaces) and Linux staging/production containers; **do not weaken `ADR-004` isolation requirements**.

**STOP CONDITION:** Stop after Phase 9 verification and report results. Do **not** start Phase 10 (Version 3) without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 9."`

---

## PHASE 10 — Version 3: Exploratory Data Analysis

### 1. Phase Number and Title
**Phase 10 — Version 3: Exploratory Data Analysis**

### 2. Version Association
`Version 3`

### 3. Purpose
Implement **Explore Data (EDA)** delivering descriptive statistics, distribution analysis, missing-value analysis, duplicate analysis, outlier analysis, correlation matrices, and deterministic plain-English Automated EDA summaries.

### 4. Scope and Expected User-Visible Result
- Navigation introduces **Analytics → Explore Data (EDA)** (`/app/eda`).
- Users select any `ready` dataset version and inspect Summary Statistics, Distributions, Correlations (Pearson & Spearman), Outliers & Missingness, Duplicate counts, and Automated EDA Findings with explicit sample size `n` and plain-English tooltips.

### 5. Prerequisites
- **Phase 9** (`Version 2`) `COMPLETED`.

### 6. Required Documentation to Read
- [EDA_ENGINE.md](../06-analytics/EDA_ENGINE.md)
- [DATABASE_DESIGN.md](../04-database-and-data/DATABASE_DESIGN.md) (`eda_results`)
- [UI_UX_SPECIFICATIONS.md](../02-design/UI_UX_SPECIFICATIONS.md) (§2.8)
- [ACCEPTANCE_CRITERIA.md](./ACCEPTANCE_CRITERIA.md) (Version 3 EDA)
- [TESTING_STRATEGY.md](./TESTING_STRATEGY.md) (§2.6)

### 7. Features to Implement
- `APP-ED-01` Descriptive Statistics (count, missing %, mean, median, mode, std dev, variance, min, max, Q1, Q3, IQR, skewness; categorical cardinality & top-K)
- `APP-ED-02` Distribution Analysis (histograms, box summaries, categorical frequency counts)
- `APP-ED-03` Correlation Analysis (Pearson & Spearman matrices + heatmap data, top-30 wide-dataset guard)
- `APP-ED-04` Outlier (IQR & `|z| > 3.0`) & Missingness / Duplicate Analysis
- `APP-ED-05` Deterministic Rule-Based Automated EDA Summary

### 8. Frontend Tasks
- [ ] Add **Explore Data (EDA)** link to sidebar under **Analytics** (`Version 3`).
- [ ] Build `/app/eda` with Dataset & Version selector, Automated EDA Summary card (citing column names, `n`, and missing-data rules), and tabs: `Summary Statistics`, `Distributions`, `Correlations`, `Outliers & Missingness`.
- [ ] Add beginner-friendly tooltips explaining statistical terms (mean vs. median, std dev, IQR, skewness) and clear unavailable-analysis notices (e.g., correlation on non-numeric/constant columns).

### 9. Backend Tasks
- [ ] Implement `domains/eda/` (`router.py`, `schemas.py`, `engine.py`, `rules.py`, `service.py`, `repository.py`).
- [ ] Compute EDA via background worker (`Pandas`, `NumPy`, `SciPy`/`DuckDB`), cache results in `eda_results` keyed by `dataset_version_id`, and return cached results rapidly (`< 100 ms` target) on revisit.
- [ ] Implement deterministic rule-based insights (`EDA_ENGINE.md` §2) with zero LLM usage.

### 10. Database and Storage Tasks
- [ ] Create Alembic migration 6 for `public.eda_results` (`UNIQUE (dataset_version_id)`) + RLS policies (`DEC-005`).

### 11. API Contracts
- `POST /api/v1/datasets/{dataset_id}/versions/{version_id}/eda` (returns cached `ready` result or `202 Accepted` with job ID)
- `GET /api/v1/datasets/{dataset_id}/versions/{version_id}/eda`

### 12. Security Requirements
- Enforce `workspace_id` ownership on EDA triggers and results; never expose sensitive raw cell values unnecessarily in summary text or logs.

### 13. Error and Loading States
- Computing progress state (`analysis_jobs`); clear messages for empty/all-null/non-numeric datasets; retry on worker failure.

### 14. Responsive and Accessibility Requirements
- Responsive stats tables with `overflow-x-auto` and `tabular-nums`; accessible tooltips (keyboard focusable) and non-color warning icons.

### 15. Testing Requirements
- `pytest` unit tests comparing computed mean, median, mode, std, variance, Q1/Q3, IQR, skewness, Pearson/Spearman correlations, duplicate counts, and IQR/Z-score outliers directly against reference `pandas`/`scipy` calculations on synthetic datasets with nulls and extreme skew.
- Wide-dataset (`> 50` numeric columns) guard test and cross-user IDOR test (`404`).

### 16. Acceptance Criteria
- [ ] All descriptive stats, distributions, correlations, duplicate/outlier/missingness metrics match verified reference calculations.
- [ ] Automated EDA summary cites exact columns, sample size `n`, and missing-data rules without LLM calls.

### 17. Definition of Done
All Phase 10 tests and acceptance criteria pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED`.

### 18. Explicit Exclusions
- Do **not** implement Visualization Studio (Phase 11), Dashboards/Reports (Phases 12–13), or AI/ML/Pipelines (V5–V7).

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`

### 20. Risks and Unresolved Decisions
- Risk: Memory pressure on correlation matrices for ultra-wide datasets (mitigated by `<= 30` non-constant numeric column default guard).

**STOP CONDITION:** Stop after Phase 10 verification and report results. Do **not** start Phase 11 without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 10."`

---

## PHASE 11 — Version 3: Visualization Studio

### 1. Phase Number and Title
**Phase 11 — Version 3: Visualization Studio**

### 2. Version Association
`Version 3`

### 3. Purpose
Implement **Visualization Studio** powered by Plotly with server-side aggregation, beginner-friendly guidance, all **nine approved Version 3 chart types**, chart saving/reopening, and PNG/SVG export.

### 4. Scope and Expected User-Visible Result
- Navigation introduces **Analytics → Visualization Studio** (`/app/visualizations`).
- Users pick a dataset version or saved SQL query, configure any of the 9 chart types (**Bar**, **Line**, **Pie**, **Scatter**, **Histogram**, **Donut**, **Area**, **Box Plot**, **Heatmap**), see non-intrusive `"Recommended"` badges, preview interactive Plotly charts, customize titles/labels/legends/palettes, save/reopen charts, and export PNG/SVG.

### 5. Prerequisites
- **Phase 10** `COMPLETED`.

### 6. Required Documentation to Read
- [VISUALIZATION_ENGINE.md](../06-analytics/VISUALIZATION_ENGINE.md)
- [DESIGN_SYSTEM.md](../02-design/DESIGN_SYSTEM.md) (§2.3 & §2.4 Chart Palettes)
- [FRONTEND_ARCHITECTURE.md](../03-architecture/FRONTEND_ARCHITECTURE.md) (§3.4 Plotly Integration)
- [DATABASE_DESIGN.md](../04-database-and-data/DATABASE_DESIGN.md) (`visualizations`)
- [UI_UX_SPECIFICATIONS.md](../02-design/UI_UX_SPECIFICATIONS.md) (§2.9)

### 7. Features to Implement
- `APP-VZ-01` All 9 Chart Types: `bar`, `line`, `pie`, `scatter`, `histogram`, `donut`, `area`, `box_plot`, `heatmap`
- `APP-VZ-02` Visual Builder Controls & Beginner-Friendly Recommendations
- `APP-VZ-03` Styling Controls (title, axis labels, legend, palette aligned to Light/Dark theme)
- `APP-VZ-04` Interactive Hover, Zoom/Pan & Legend Toggle
- `APP-VZ-05` Save/Reopen Charts (`visualizations`) & Export PNG/SVG

### 8. Frontend Tasks
- [ ] Add **Visualization Studio** link to sidebar under **Analytics** (`Version 3`).
- [ ] Install `plotly.js` / `react-plotly.js` and build shared `<PlotlyChart />` (`next/dynamic(..., { ssr: false })`, `responsive: true`, `ResizeObserver` for sidebar `248px ↔ 72px` reflow, Light/Dark theme layout sync).
- [ ] Build 2-column `/app/visualizations` Studio: left config panel (`320px`: data source, 9 chart types with plain-English hints & `"Recommended"` badges that guide without forcing, axes/group/aggregation/sort/top-N, styling) and right live Plotly canvas (`Save`, `Reopen`, `Export PNG`, `Export SVG`).

### 9. Backend Tasks
- [ ] Implement `domains/visualizations/` (`router.py`, `schemas.py`, `aggregator.py`, `service.py`, `repository.py`).
- [ ] Implement server-side DuckDB/Pandas aggregation (`POST /api/v1/visualizations/render-data`) for all 9 chart types: Top-8 + `"Other"` pie/donut grouping, `5,000`-point deterministic scatter sampling with sample notice, server-side histogram binning, box plot quartile summaries, and 2D pivot/correlation heatmaps.
- [ ] Implement `visualizations` CRUD (`chart_config` JSONB) and compatibility validation returning plain-English guidance on invalid column/chart combinations.

### 10. Database and Storage Tasks
- [ ] Create Alembic migration 7 for `public.visualizations` (with `chart_type` check constraint covering all 9 types + source check constraint) and RLS policies (`DEC-005`).

### 11. API Contracts
- `GET /api/v1/projects/{project_id}/visualizations`
- `POST /api/v1/projects/{project_id}/visualizations`
- `POST /api/v1/visualizations/render-data`
- `PATCH / DELETE /api/v1/visualizations/{viz_id}`

### 12. Security Requirements
- Verify ownership of target `project_id`, `dataset_version_id`, and `saved_query_id` (`ADR-006`).
- Saved queries powering visualizations must pass the same read-only AST/isolation validator (`ADR-004`).

### 13. Error and Loading States
- Skeleton fallback while Plotly dynamic chunk or aggregation loads; plain-English validation messages (e.g., Pie negative values, Histogram on non-numeric column); sample-size notice on sampled scatter plots.

### 14. Responsive and Accessibility Requirements
- Config panel stacks above `100%` width chart canvas below `1024px`; min height `280px` mobile / `340px+` desktop; colorblind-conscious palette + hover tooltips.

### 15. Testing Requirements
- `pytest` unit/integration tests verifying aggregation/binning/quartile/sampling math for all 9 chart types and invalid-config `422` errors.
- Cross-user IDOR tests on `/visualizations*` and `/render-data`.
- Playwright E2E test: Build and save chart → Reopen → Switch chart type → Export PNG/SVG.

### 16. Acceptance Criteria
- [ ] All 9 approved chart types render accurately using server-side aggregation in a beginner-friendly interface.
- [ ] Charts can be saved, reopened, edited, and exported as PNG/SVG.
- [ ] Theme switching (`Light`/`Dark`) updates chart canvas cleanly.

### 17. Definition of Done
All Phase 11 tests and acceptance criteria pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED`.

### 18. Explicit Exclusions
- Do **not** implement Dashboards (Phase 12), Reports (Phase 13), or V5–V7 features.

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`, `ACCEPTANCE_CRITERIA.md` (if export specifics refined).

### 20. Risks and Unresolved Decisions
- Risk: Plotly bundle size (mitigated by `next/dynamic` `ssr: false` code-splitting only on chart routes).

**STOP CONDITION:** Stop after Phase 11 verification and report results. Do **not** start Phase 12 (Version 4) without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 11."`

---

## PHASE 12 — Version 4: Dashboards

### 1. Phase Number and Title
**Phase 12 — Version 4: Dashboards**

### 2. Version Association
`Version 4`

### 3. Purpose
Implement interactive multi-widget **Dashboards** allowing users to combine saved visualizations and KPI cards on an adjustable grid, apply structured dashboard-level filters, and handle missing or stale source data gracefully.

### 4. Scope and Expected User-Visible Result
- Navigation introduces **Analytics → Dashboards** (`/app/dashboards`).
- Users create/rename/save/reopen dashboards, add saved charts and KPI cards, drag/resize widgets on a 12-column grid in Edit Mode, configure global filters (category, date range, numeric range), and watch compatible widgets update dynamically in View Mode.
- Stale-version badges or `"Filter not applicable"` / missing-source notices display cleanly without crashing the whole dashboard.

### 5. Prerequisites
- **Phase 11** (`Version 3`) `COMPLETED`.

### 6. Required Documentation to Read
- [DASHBOARD_DESIGN.md](../06-analytics/DASHBOARD_DESIGN.md)
- [PLATFORM_WORKFLOWS_AND_FEATURE_BEHAVIOUR.md](../01-product/PLATFORM_WORKFLOWS_AND_FEATURE_BEHAVIOUR.md) (§4.8, §6 Stale Output Awareness)
- [DATABASE_DESIGN.md](../04-database-and-data/DATABASE_DESIGN.md) (`dashboards`, `dashboard_components`)
- [UI_UX_SPECIFICATIONS.md](../02-design/UI_UX_SPECIFICATIONS.md) (§2.10)
- [API_DESIGN.md](../03-architecture/API_DESIGN.md) (§2.7)

### 7. Features to Implement
- `APP-DB-01` Dashboard Grid Builder (add, arrange, resize widgets)
- `APP-DB-02` KPI Summary Cards (metric, label, aggregation, format)
- `APP-DB-03` Interactive Global Filters (structured JSON predicates)
- `APP-DB-04` Save, Reopen, Delete & Missing/Stale Source Handling

### 8. Frontend Tasks
- [ ] Add **Dashboards** link to sidebar under **Analytics** (`Version 4`).
- [ ] Build `/app/dashboards` list and `/app/dashboards/[dashboardId]` canvas (`Edit Layout` vs `View Mode` toggle, 12-column grid e.g. `react-grid-layout`, `Add KPI Card`, `Add Saved Chart`, Global Filter bar).
- [ ] Render per-widget loading, error, `"Filter not applicable"`, deleted-source warning, and stale-dataset-version badge (`v1` used when `v2` exists).

### 9. Backend Tasks
- [ ] Implement `domains/dashboards/` (`router.py`, `schemas.py`, `service.py`, `query_runner.py`, `repository.py`).
- [ ] Implement `POST /api/v1/dashboards/{dashboard_id}/query` validating structured JSON filter predicates (`{column, operator, value}` — never raw SQL fragments), checking per-widget column compatibility, executing parameterized DuckDB aggregations across widgets, and handling missing/deleted source visualizations gracefully per widget.

### 10. Database and Storage Tasks
- [ ] Create Alembic migration 8 for `public.dashboards` and `public.dashboard_components` + RLS policies (`DEC-005`).

### 11. API Contracts
- `GET/POST /api/v1/projects/{project_id}/dashboards`
- `GET/PATCH/DELETE /api/v1/dashboards/{dashboard_id}`
- `POST /api/v1/dashboards/{dashboard_id}/query`

### 12. Security Requirements
- Verify ownership of the dashboard AND every referenced visualization/dataset/saved query (`ADR-006`).
- Reject arbitrary SQL strings in filter payloads; allow strictly typed predicate operators.

### 13. Error and Loading States
- Per-widget error isolation (one broken widget does not crash sibling widgets); empty state when dashboard has 0 widgets.

### 14. Responsive and Accessibility Requirements
- 12-column desktop grid stacks automatically into a single-column vertical flow on mobile (`< 768px`) preserving reading order; keyboard-accessible filter controls and Edit/View toggle.

### 15. Testing Requirements
- `pytest` integration tests for layout persistence, KPI scalar math, structured filter injection, non-applicable filter handling, deleted-source graceful widget fallback, and cross-user IDOR (`404`).
- Playwright E2E test: Create dashboard → Add KPI + 2 charts → Resize/arrange → Save → Reopen → Apply filter → Verify live widget refresh.

### 16. Acceptance Criteria
- [ ] Dashboards persist layout, KPI cards, charts, and filters cleanly in Supabase PostgreSQL.
- [ ] Global filters update compatible widgets with real backend data while flagging incompatible/stale/missing sources gracefully.

### 17. Definition of Done
All Phase 12 tests and acceptance criteria pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED`.

### 18. Explicit Exclusions
- Do **not** implement Reports (Phase 13), public anonymous share links, or V5–V7 features.

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`

### 20. Risks and Unresolved Decisions
- Risk: Slow multi-widget dashboard load if widgets run sequentially without concurrency bounds (run bounded parallel widget queries within workspace limits).

**STOP CONDITION:** Stop after Phase 12 verification and report results. Do **not** start Phase 13 without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 12."`

---

## PHASE 13 — Version 4: Reports

### 1. Phase Number and Title
**Phase 13 — Version 4: Reports**

### 2. Version Association
`Version 4`

### 3. Purpose
Implement **Reports** enabling users to assemble executive summaries, dataset context, EDA statistics, saved charts, findings, conclusions, and user-authored recommendations, preview the report, and securely export to **PDF**, **Excel (`.xlsx`)**, and **CSV**.

### 4. Scope and Expected User-Visible Result
- Navigation introduces **Analytics → Reports** (`/app/reports`).
- Users create a report inside a project, select dataset version(s), EDA statistics, saved visualizations, and author executive summary, conclusions, and recommendations; preview the assembled report; generate **PDF**, **Excel (`.xlsx`)**, and **CSV** exports; and download past reports securely from Report History.

### 5. Prerequisites
- **Phase 12** `COMPLETED`.

### 6. Required Documentation to Read
- [REPORTING_DESIGN.md](../06-analytics/REPORTING_DESIGN.md)
- [PLATFORM_WORKFLOWS_AND_FEATURE_BEHAVIOUR.md](../01-product/PLATFORM_WORKFLOWS_AND_FEATURE_BEHAVIOUR.md) (§4.9)
- [DATA_INGESTION.md](../04-database-and-data/DATA_INGESTION.md) (Formula-injection protection)
- [DATABASE_DESIGN.md](../04-database-and-data/DATABASE_DESIGN.md) (`reports`, `stored_files`, `analysis_jobs`)
- [UI_UX_SPECIFICATIONS.md](../02-design/UI_UX_SPECIFICATIONS.md) (§2.11)

### 7. Features to Implement
- `APP-RP-01` Analysis Summary Builder (Executive summary, dataset description & version, EDA stats, charts, findings, conclusions, user-authored recommendations)
- `APP-RP-02` Multi-Format Export (`PDF` via Playwright headless Chromium [preferred on native Windows to avoid GTK/Pango DLL dependencies] or WeasyPrint + Kaleido static chart PNGs; `Excel .xlsx` via `openpyxl`; `CSV` via streaming `pyarrow`/`csv`)
- `APP-RP-03` Report History & Authenticated Downloads

### 8. Frontend Tasks
- [ ] Add **Reports** link to sidebar under **Analytics** (`Version 4`).
- [ ] Build `/app/reports` workspace: Report builder form (project, dataset version, EDA summary toggle, saved charts selector, editable executive summary/findings/conclusions/user-authored recommendations with clear badge distinguishing computed findings vs. user-written commentary), live Report Preview pane, Export format buttons (`PDF`, `XLSX`, `CSV`), and Report History table with status polling and `Download` button.

### 9. Backend Tasks
- [ ] Implement `domains/reports/` (`router.py`, `schemas.py`, `pdf_renderer.py`, `excel_renderer.py`, `csv_renderer.py`, `service.py`, `repository.py`).
- [ ] Render charts statically using Kaleido (or equivalent server-side Plotly PNG export) for PDF embedding; include mandatory Context & Methodology Header (title, timestamp, project, dataset name & exact `version`, total rows, active filters, missing-data disclosures).
- [ ] Implement formula-injection protection on **CSV** and **Excel (`.xlsx`)** text cells (`=`, `+`, `-`, `@`, `\t`, `\r`, including after leading whitespace) while preserving real numeric negatives (`-42.50`) as numeric values.
- [ ] Store generated report artifacts in private `StorageAdapter` (`file_role = 'report_export'`) and stream via authenticated `GET /api/v1/reports/{report_id}/download` (`Content-Disposition: attachment`, `X-Content-Type-Options: nosniff`).

### 10. Database and Storage Tasks
- [ ] Create Alembic migration 9 for `public.reports` + RLS policies (`DEC-005`).

### 11. API Contracts
- `GET/POST /api/v1/projects/{project_id}/reports` (`POST` returns `202 Accepted` with `report_id`, `job_id`)
- `GET /api/v1/reports/{report_id}/download`

### 12. Security Requirements
- Zero public unauthenticated S3/storage URLs (`REPORTING_DESIGN.md` §3).
- Sanitize HTML inputs rendered into PDF templates (block HTML/script injection / SSRF inside WeasyPrint/Playwright PDF rendering by disallowing external network loads during PDF generation).
- Enforce formula neutralization on CSV/XLSX text exports.

### 13. Error and Loading States
- Async generation status (`queued`, `running`, `ready`, `failed`) with retry button; clear empty state when 0 reports exist.

### 14. Responsive and Accessibility Requirements
- Accessible report section builder and preview on desktop/tablet/mobile; high-contrast PDF & UI tables.

### 15. Testing Requirements
- `pytest` unit/integration tests for PDF, XLSX, and CSV generation, methodology header accuracy, formula-injection neutralization (`" =CMD..."`, `"\t+1..."`), negative number preservation, and SSRF/HTML injection sanitization in PDF templates.
- Cross-user IDOR tests on `/reports` and `/reports/{id}/download` (`404`).
- Playwright E2E test: Build report → Preview → Export PDF, XLSX, CSV → Download from History.

### 16. Acceptance Criteria
- [ ] Users can build, preview, save, and export reports in PDF, Excel (`.xlsx`), and CSV containing accurate dataset version metadata, stats, charts, findings, conclusions, and user-authored recommendations.
- [ ] Formula-injection and PDF template sanitization tests pass.
- [ ] Downloads enforce server-side authentication and workspace ownership.

### 17. Definition of Done
All Phase 13 tests and acceptance criteria pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED`.

### 18. Explicit Exclusions
- Do **not** invent AI-generated recommendations or implement Version 5 AI Data Analyst (Phase 14), ML Lab (Phase 15), or Pipelines (Phase 16).

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`, `ACCEPTANCE_CRITERIA.md` (verify V4 gate complete).

### 20. Risks and Unresolved Decisions
- Risk: External URL / local-file SSRF inside HTML-to-PDF rendering (mitigated by strict HTML escaping and disabling external resource fetching in the PDF renderer).

**STOP CONDITION:** Stop after Phase 13 (Version 4) verification and report results. Do **not** start Phase 14 (Version 5) without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 13."`

---

## PHASE 14 — Version 5: AI Data Analyst

### 1. Phase Number and Title
**Phase 14 — Version 5: AI Data Analyst**

### 2. Version Association
`Version 5`

### 3. Purpose
Implement the schema-grounded, evidence-backed **AI Data Analyst** enabling natural-language questions over authorized dataset versions with strict prompt-injection defenses, read-only SQL/sandboxed Python execution, assumption explanations, and optional visualizations.

### 4. Scope and Expected User-Visible Result
- Navigation introduces **Intelligence → AI Data Analyst** (`/app/ai-analyst`).
- Users select an authorized project & dataset version, ask plain-English questions, view computed answers alongside an expandable **Evidence Drawer** (exact dataset version, columns used, generated SQL/Python, row count, assumptions, and clear separation between **Computed Facts** vs. **AI Interpretation**), and optionally open recommended charts in Visualization Studio.

### 5. Prerequisites
- **Phase 13** (`Version 4`) `COMPLETED`.
- Owner approvals resolved for `DEC-020` (LLM provider, zero-retention data privacy terms, **isolated no-network container/microVM Python sandbox runtime**, and per-user rate/token budgets).
- **Native Windows Sandbox Gate (`BLOCKED` until approved):** Native Windows Python virtual environments cannot provide an isolated no-network container/microVM sandbox for AI-generated Python execution. Phase 14 must remain `BLOCKED` until the owner approves an external/cloud sandbox or container/microVM runtime.

### 6. Required Documentation to Read
- [AI_ANALYST_ARCHITECTURE.md](../07-future-intelligence/AI_ANALYST_ARCHITECTURE.md)
- [AI_SAFETY_AND_VALIDATION.md](../07-future-intelligence/AI_SAFETY_AND_VALIDATION.md)
- [SQL_ENGINE_DESIGN.md](../04-database-and-data/SQL_ENGINE_DESIGN.md)
- [DATA_PRIVACY.md](../05-security/DATA_PRIVACY.md) (§3)
- [DATABASE_DESIGN.md](../04-database-and-data/DATABASE_DESIGN.md) (§4 `ai_conversations`, `ai_messages`)

### 7. Features to Implement
- `FUT-AI-01` Natural-Language Q&A, Context-Aware Dataset Selection, Schema-Grounded SQL/Python Generation, Sandboxed Execution, Evidence Drawer, Assumption/Uncertainty Disclosures, Optional Chart Recommendation, and Safety/Quota Controls.

### 8. Frontend Tasks
- [ ] Add **AI Data Analyst** link to sidebar under **Intelligence** (`Version 5`).
- [ ] Build `/app/ai-analyst` workspace: project/dataset/version selector, conversation panel, optional `"Inspect before running"` confirmation toggle, clear separation of **Computed Facts** (table/numbers) vs. **AI Explanation & Assumptions**, expandable **Evidence Drawer** (SQL/Python executed + dataset version), `"Open in Visualization Studio"` button, and clear limitation/error callouts.

### 9. Backend Tasks
- [ ] Implement `domains/ai/` (`router.py`, `schemas.py`, `provider_adapter.py`, `context_builder.py`, `validator.py`, `python_sandbox.py`, `service.py`, `repository.py`).
- [ ] Implement `AIProviderAdapter` sending minimal metadata (schema, types, summary stats — respecting `DEC-020` privacy rules) with untrusted-data delimiters.
- [ ] Route generated SQL strictly through Phase 9 `sqlglot` AST validator + isolated DuckDB (`ADR-004`).
- [ ] Route any generated Python strictly through an isolated no-network container/microVM sandbox (`pandas`, `numpy`, `scipy`, `statsmodels` AST import allowlist only, strict CPU/RAM/timeout limits).
- [ ] Enforce per-user rate/token quotas (`429`).

### 10. Database and Storage Tasks
- [ ] Create Alembic migration 10 for `public.ai_conversations` and `public.ai_messages` + RLS policies (`DEC-005`).

### 11. API Contracts
- `GET/POST /api/v1/projects/{project_id}/ai/conversations`
- `POST /api/v1/ai/conversations/{conversation_id}/messages`
- `POST /api/v1/ai/messages/{message_id}/execute` *(when inspect-before-run enabled)*

### 12. Security Requirements
- Never send `AI_API_KEY` to browser; never send raw dataset rows unless explicitly configured & disclosed.
- Treat all dataset cell values as untrusted data, never system instructions.
- Enforce `workspace_id` ownership before context extraction and execution.

### 13. Error and Loading States
- Streaming/stepwise progress (`Analyzing schema...` → `Running verified query...`); clear error messages on insufficient columns, safety rejections, timeouts, or LLM quota limits without inventing numbers.

### 14. Responsive and Accessibility Requirements
- Responsive conversation layout and accessible Evidence Drawer (`aria-expanded`), keyboard-navigable chart preview.

### 15. Testing Requirements
- Prompt-injection test suite: malicious instructions embedded in CSV cell values must never trigger write SQL, unauthorized tables, or OS access.
- Validation tests: mocked LLM returning `DROP TABLE`, `os.system`, or `read_csv('/etc/passwd')` is rejected 100% before execution.
- Hallucination guard tests: verify insufficient-column questions return transparent limitation statements rather than fabricated numbers.

### 16. Acceptance Criteria
- [ ] AI answers reference real verified SQL/Python execution outputs with inspectable evidence and assumption explanations.
- [ ] Prompt-injection and unsafe code/SQL rejection tests pass 100%.

### 17. Definition of Done
All Phase 14 tests and acceptance criteria pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED`.

### 18. Explicit Exclusions
- Do **not** implement Machine Learning Lab (Phase 15) or Data Pipelines (Phase 16).

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`, `API_DESIGN.md` (add V5 endpoints), `DATABASE_DESIGN.md` (move `ai_*` tables from future to active).

### 20. Risks and Unresolved Decisions
- **Blocked until resolved:** `DEC-020` (LLM provider, zero-retention terms, Python sandbox runtime, token budget).

**STOP CONDITION:** Stop after Phase 14 verification and report results. Do **not** start Phase 15 (Version 6) without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 14."`

---

## PHASE 15 — Version 6: Machine Learning Lab

### 1. Phase Number and Title
**Phase 15 — Version 6: Machine Learning Lab**

### 2. Version Association
`Version 6`

### 3. Purpose
Implement **Machine Learning Lab** (Scikit-learn) supporting guided, leakage-safe **Regression**, **Classification**, and **Clustering** workflows with train/test splitting, asynchronous training, model comparison, evaluation metrics, and feature importance.

### 4. Scope and Expected User-Visible Result
- Navigation introduces **Intelligence → Machine Learning Lab** (`/app/ml-lab`).
- Users select a `ready` dataset version, choose Regression, Classification, or Clustering, select target (for supervised tasks) and features, configure train/test split, train multiple baseline algorithms asynchronously, inspect metrics & confusion matrix / residual / feature-importance charts, compare models side-by-side, and view leakage/limitation warnings.

### 5. Prerequisites
- **Phase 14** (`Version 5`) `COMPLETED` (or `Phase 13` if owner explicitly reorders V5/V6 — check `IMPLEMENTATION_PROGRESS.md` & ask owner if V5 skipped).

### 6. Required Documentation to Read
- [MACHINE_LEARNING_ARCHITECTURE.md](../07-future-intelligence/MACHINE_LEARNING_ARCHITECTURE.md)
- [DATABASE_DESIGN.md](../04-database-and-data/DATABASE_DESIGN.md) (§4 `ml_experiments`, `ml_models`)
- [DATA_PROCESSING.md](../04-database-and-data/DATA_PROCESSING.md) (Worker resource limits)
- [TESTING_STRATEGY.md](../09-quality-and-planning/TESTING_STRATEGY.md) (§2.9)

### 7. Features to Implement
- `FUT-ML-01` Guided Regression, Classification & Clustering Workflows (`Scikit-learn`), Leakage-Safe `train_test_split` + `Pipeline`/`ColumnTransformer`, Async Training (`analysis_jobs`), Evaluation Metrics, Model Comparison, Feature Importance, Reproducibility Metadata, and Model Limitations.

### 8. Frontend Tasks
- [ ] Add **Machine Learning Lab** link to sidebar under **Intelligence** (`Version 6`).
- [ ] Build `/app/ml-lab` wizard & experiment view: task selector (`Regression`, `Classification`, `Clustering`), dataset/version & target/feature selector (with automatic ID-column / constant-column / class-imbalance warnings), split ratio & random-seed controls, algorithm multi-select, training job progress bar, side-by-side Model Comparison table, Plotly Evaluation & Feature Importance charts, and plain-English metric/limitation explanations.

### 9. Backend Tasks
- [ ] Implement `domains/ml/` (`router.py`, `schemas.py`, `trainer.py`, `leakage_checks.py`, `service.py`, `repository.py`).
- [ ] Enforce `train_test_split` **before** fitting any imputer, encoder, or scaler inside `sklearn.pipeline.Pipeline` + `ColumnTransformer` (fit strictly on `X_train`).
- [ ] Execute training asynchronously in bounded worker processes (`analysis_jobs`, using import-safe Windows `spawn`-compatible `multiprocessing` entrypoints and Job Object / timeout enforcement), compute metrics (`RMSE/MAE/R²`, `Accuracy/Precision/Recall/F1/ROC-AUC/Confusion Matrix`, `Silhouette Score`), extract feature importance/coefficients, and persist artifacts safely (`skops` or workspace-scoped private `joblib` never loaded from untrusted uploads).

### 10. Database and Storage Tasks
- [ ] Create Alembic migration 11 for `public.ml_experiments` and `public.ml_models` + RLS policies (`DEC-005`) and `stored_files` role for model artifacts.

### 11. API Contracts
- `GET/POST /api/v1/projects/{project_id}/ml/experiments`
- `GET /api/v1/ml/experiments/{experiment_id}` (status, compared `ml_models`, metrics, feature importance, warnings)
- `DELETE /api/v1/ml/experiments/{experiment_id}`

### 12. Security Requirements
- Enforce `workspace_id` ownership on experiments, models, and artifacts (`ADR-006`).
- Never deserialize user-uploaded pickle/joblib files (only internally generated artifacts using `skops` / verified internal keys).
- Enforce worker memory/CPU/time caps to prevent training OOM DoS.

### 13. Error and Loading States
- Async job progress (`queued`, `running`, `succeeded`, `failed`, `cancelled`); clear validation errors (e.g., Regression selected on non-numeric target, insufficient rows for split, single-class target).

### 14. Responsive and Accessibility Requirements
- Responsive experiment builder and accessible comparison tables + Plotly evaluation charts.

### 15. Testing Requirements
- Automated leakage test proving imputer/scaler statistics are computed *exclusively* from `X_train` (`TESTING_STRATEGY.md` §2.9).
- Unit/integration tests for Regression, Classification, and Clustering workflows, reproducibility with fixed seed, ID-column warnings, worker timeout handling, and cross-user IDOR (`404`).

### 16. Acceptance Criteria
- [ ] Regression, Classification, and Clustering models train asynchronously with zero train/test data leakage.
- [ ] Model comparison, evaluation metrics, feature importance, and limitation warnings render accurately and persist with `dataset_version_id`.

### 17. Definition of Done
All Phase 15 tests and acceptance criteria pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED`.

### 18. Explicit Exclusions
- Do **not** implement Data Pipelines (Phase 16) or external model deployment endpoints outside ML Lab scope.

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`, `API_DESIGN.md` (add V6 endpoints), `DATABASE_DESIGN.md` (move `ml_*` tables to active).

### 20. Risks and Unresolved Decisions
- Risk: Large one-hot encoding explosions on high-cardinality string columns (mitigate with top-K/frequency encoding or high-cardinality warning).

**STOP CONDITION:** Stop after Phase 15 verification and report results. Do **not** start Phase 16 (Version 7) without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 15."`

---

## PHASE 16 — Version 7: Data Pipelines

### 1. Phase Number and Title
**Phase 16 — Version 7: Data Pipelines**

### 2. Version Association
`Version 7`

### 3. Purpose
Implement **Data Pipelines** allowing users to connect import steps, cleaning operations, and SQL transformations into repeatable directed workflows (DAGs) with preview, manual execution, cron/interval scheduling, monitoring, retries, and failure diagnostics.

### 4. Scope and Expected User-Visible Result
- Navigation introduces **Intelligence → Data Pipelines** (`/app/pipelines`).
- Users create a pipeline inside a project, add connected import, Data Cleaning, and SQL Lab steps, validate the DAG, preview intermediate/final outputs, run manually (`Run Now`) or configure a schedule, monitor step-by-step run logs/row counts, and retry failed runs cleanly without duplicating data.

### 5. Prerequisites
- **Phase 15** (`Version 6`) `COMPLETED` (and durable background worker/scheduler infrastructure `ADR-005` operational).

### 6. Required Documentation to Read
- [DATA_PIPELINE_ARCHITECTURE.md](../07-future-intelligence/DATA_PIPELINE_ARCHITECTURE.md)
- [DATA_CLEANING_ENGINE.md](../06-analytics/DATA_CLEANING_ENGINE.md)
- [SQL_ENGINE_DESIGN.md](../04-database-and-data/SQL_ENGINE_DESIGN.md)
- [DATABASE_DESIGN.md](../04-database-and-data/DATABASE_DESIGN.md) (§4 `pipelines`, `pipeline_steps`, `pipeline_runs`)
- [MONITORING_AND_LOGGING.md](../08-infrastructure/MONITORING_AND_LOGGING.md)

### 7. Features to Implement
- `FUT-PL-01` Pipeline Builder (Import, Cleaning & SQL Steps), DAG Validation, Step Preview, Manual Execution, Cron/Interval Scheduling, Run & Step Monitoring, Idempotent Retries, and Failure Diagnostics.

### 8. Frontend Tasks
- [ ] Add **Data Pipelines** link to sidebar under **Intelligence** (`Version 7`).
- [ ] Build `/app/pipelines` list & builder: step palette (`Import/Dataset`, `Clean Step`, `SQL Step`), directed step canvas/list showing dependencies, per-step config panel, Preview Output modal, Schedule editor (cron/interval + enable/disable), `Run Now` action, and Run Monitor showing step-level status, duration, row counts, safe failure logs, and `Retry` button.

### 9. Backend Tasks
- [ ] Implement `domains/pipelines/` (`router.py`, `schemas.py`, `dag_validator.py`, `runner.py`, `scheduler.py`, `service.py`, `repository.py`).
- [ ] Validate DAG acyclicity, step schema compatibility, and AST/read-only SQL rules (`ADR-004`) before saving or running.
- [ ] Execute steps sequentially/topologically in isolated worker contexts producing deterministic output `dataset_versions` with idempotency keys so retries never duplicate rows or corrupt prior versions.
- [ ] Enforce per-workspace max concurrent scheduled pipelines and step timeouts.

### 10. Database and Storage Tasks
- [ ] Create Alembic migration 12 for `public.pipelines`, `public.pipeline_steps`, `public.pipeline_runs` (plus step-run records) and RLS policies (`DEC-005`).

### 11. API Contracts
- `GET/POST /api/v1/projects/{project_id}/pipelines`
- `GET/PATCH/DELETE /api/v1/pipelines/{pipeline_id}`
- `POST /api/v1/pipelines/{pipeline_id}/preview`, `/run`
- `GET /api/v1/pipelines/{pipeline_id}/runs`, `POST /api/v1/pipeline-runs/{run_id}/retry`

### 12. Security Requirements
- Enforce `workspace_id` ownership on every pipeline, step dataset, SQL step, schedule trigger, and run log (`ADR-006`).
- If external connectors are deferred (`DATA_PIPELINE_ARCHITECTURE.md` §1), keep source steps scoped to authorized workspace datasets/storage uploads unless an encrypted credential vault is explicitly designed & approved.

### 13. Error and Loading States
- Step-by-step live status badges; clear failure diagnostics identifying exact failing step index and schema drift reason without exposing internal paths/secrets.

### 14. Responsive and Accessibility Requirements
- Accessible step builder and run-history tables across desktop/tablet/mobile.

### 15. Testing Requirements
- DAG cycle detection & invalid-step rejection tests.
- Idempotency & retry tests verifying failed step recovery produces exact expected output without duplicate rows (`TESTING_STRATEGY.md` §2.9).
- Workspace concurrency quota tests and cross-user IDOR tests (`404`).

### 16. Acceptance Criteria
- [ ] Users can build, preview, execute, schedule, monitor, and retry multi-step pipelines reliably.
- [ ] Retries are idempotent and failures surface clear step-level diagnostics.

### 17. Definition of Done
All Phase 16 tests and acceptance criteria pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED`.

### 18. Explicit Exclusions
- Do **not** add unencrypted third-party DB credential storage or unapproved enterprise multi-tenant admin consoles.

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`, `API_DESIGN.md` (add V7 endpoints), `DATABASE_DESIGN.md` (move `pipeline*` tables to active).

### 20. Risks and Unresolved Decisions
- Risk: Unbounded overlapping scheduled runs if a slow pipeline overlaps its next cron tick (prevent concurrent duplicate runs per pipeline via run-lock).

**STOP CONDITION:** Stop after Phase 16 verification and report results. Do **not** start Phase 17 without explicit owner instruction.

> **Direct Execution Instruction:** `"Start Implementation Phase 16."`

---

## PHASE 17 — Final Platform Quality and Production Readiness

### 1. Phase Number and Title
**Phase 17 — Final Platform Quality and Production Readiness**

### 2. Version Association
`Versions 1–7 (Production Gate)`

### 3. Purpose
Perform full-system regression, security, performance, accessibility, backup/restore, logging/monitoring, and deployment verification across all implemented versions (Versions 1–7) to prepare the platform safely for production launch.

### 4. Scope and Expected User-Visible Result
- All Modules across Versions 1–7 operate cohesively in a hardened staging/production-like environment with verified backups, monitoring alerts, security headers, accessibility compliance, and zero critical/high defects.

### 5. Prerequisites
- **Phases 1–16** `COMPLETED`.
- Owner approvals finalized for `DEC-016` (production compute/region/S3 vendor), `DEC-017` (post-30-day account deletion purge & retry verification), and `DEC-018` (backup/PITR retention, backup-aging disclosure, and audit log retention).

### 6. Required Documentation to Read
- [DEPLOYMENT_ARCHITECTURE.md](../08-infrastructure/DEPLOYMENT_ARCHITECTURE.md)
- [BACKUP_AND_RECOVERY.md](../08-infrastructure/BACKUP_AND_RECOVERY.md)
- [MONITORING_AND_LOGGING.md](../08-infrastructure/MONITORING_AND_LOGGING.md)
- [SCALABILITY_PLAN.md](../08-infrastructure/SCALABILITY_PLAN.md)
- [SECURITY_REQUIREMENTS.md](../05-security/SECURITY_REQUIREMENTS.md)
- [ACCEPTANCE_CRITERIA.md](./ACCEPTANCE_CRITERIA.md)
- [RISK_REGISTER.md](./RISK_REGISTER.md)

### 7. Features to Implement
- Cloud/staging production deployment manifests/Docker hardening (built and verified in CI/staging targets, without requiring local Windows Docker Desktop), observability dashboards & alert rules, automated backup restore drill scripts, and final security/accessibility/performance remediation.

### 8. Frontend Tasks
- [ ] Run production `next build` bundle & performance audit across all routes.
- [ ] Complete full WCAG 2.1 AA accessibility & Light/Dark/System contrast audit across all modules (V1–V7).
- [ ] Verify all public legal/privacy disclosures accurately describe backup aging (`DEC-018`) and AI/data handling.

### 9. Backend Tasks
- [ ] Verify connection pooling (Supavisor/`PgBouncer`), worker scaling limits, rate-limit thresholds, and health probes (`/health/live`, `/health/ready`).
- [ ] Verify structured JSON logs, correlation IDs, 5xx/latency/queue/RAM alerts, and zero secret/PII leakage across all services.
- [ ] Verify scheduled post-30-day account purge + retry/dead-letter handling end-to-end (`DEC-017`).

### 10. Database and Storage Tasks
- [ ] Execute mandatory **Staging Backup & Restore Drill** (`BACKUP_AND_RECOVERY.md` §3): provision clean staging PostgreSQL, restore snapshot, verify `alembic current`, verify row counts, and verify restored `dataset_version` resolves to S3 Object Storage.
- [ ] Verify S3 bucket encryption, private access block, object versioning, and 24-hour query export expiry lifecycle rules.

### 11. API Contracts
- Full OpenAPI schema validation (`FastAPI /openapi.json` vs. `API_DESIGN.md` & frontend TypeScript types).

### 12. Security Requirements
- Full OWASP Top 10 & IDOR regression sweep across every endpoint (V1–V7).
- Verify TLS/HSTS, CSP, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, secret rotation runbook, and zero committed credentials.

### 13. Error and Loading States
- Chaos/fault-injection checks on DB, storage, worker crash (Windows Job Object / `TerminateProcess` locally; `SIGKILL` orphan temp-dir sweeper in Linux staging), and LLM timeout paths.

### 14. Responsive and Accessibility Requirements
- Full cross-browser & responsive verification (`375px`, `768px`, `1024px`, `1280px+`) with zero horizontal overflow or trapped keyboard focus.

### 15. Testing Requirements
- Full `pytest` (unit + integration + security + ML leakage + pipeline idempotency + performance) suite passes 100%.
- Full Vitest + Playwright E2E regression suite across Versions 1–7 passes 100%.
- Load & concurrency test confirming DuckDB query isolation, worker scaling, and API responsiveness under multi-user load.

### 16. Acceptance Criteria
- [ ] Every acceptance criterion in [ACCEPTANCE_CRITERIA.md](./ACCEPTANCE_CRITERIA.md) across Versions 1–7 passes.
- [ ] Staging backup/restore drill passes and is documented.
- [ ] Monitoring, alerting, security headers, and zero-defect production checklist signed off.

### 17. Definition of Done
All Phase 17 tests, drills, and acceptance criteria pass; `IMPLEMENTATION_PROGRESS.md` updated to `COMPLETED` and production release readiness report delivered.

### 18. Explicit Exclusions
- Do **not** introduce unapproved features (pricing, teams, RBAC, enterprise admin) during production hardening.

### 19. Files and Documentation to Update
- `IMPLEMENTATION_PROGRESS.md`, `README.md`, `PROJECT_CONTEXT.md`, `RISK_REGISTER.md` (update mitigated risk status).

### 20. Risks and Unresolved Decisions
- **Blocked until resolved:** `DEC-016`, `DEC-017`, `DEC-018`.
- Risk: Unverified restore drill (`RSK-10`) — must execute and verify real restore before launch.

**STOP CONDITION:** Stop after Phase 17 production-readiness verification and deliver the final go-live checklist to the project owner.

> **Direct Execution Instruction:** `"Start Implementation Phase 17."`

---

## Related Documents

- [Implementation Progress Tracker](./IMPLEMENTATION_PROGRESS.md)
- [Development Roadmap](./DEVELOPMENT_ROADMAP.md)
- [Project Context & Decision Register](./PROJECT_CONTEXT.md)
- [Acceptance Criteria](./ACCEPTANCE_CRITERIA.md)
- [Testing Strategy](./TESTING_STRATEGY.md)
