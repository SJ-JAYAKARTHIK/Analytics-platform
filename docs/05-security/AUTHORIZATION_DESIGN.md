# Authorization Design

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Server-Side Workspace Ownership Model — `ADR-006` & `DEC-005` Strict PostgREST RLS Deny-All)  

---

## Simple Explanation

**Authentication** proves *who* you are; **authorization** checks *what* you are allowed to touch. Even if User B guesses the UUID of User A's project, dataset, SQL query, or PDF report, our backend must verify ownership on the server before returning a single row or byte.

---

## 1. Personal Workspace Authorization Model (`CONFIRMED` for V1–V4)

Because team/member management and complex role interfaces are explicitly out of scope (`CONFIRMED`), authorization in Versions 1–4 is clean, strict, and unambiguous:

- Every registered user owns **one personal workspace** (`workspaces.owner_user_id == user.id`).
- Every project, dataset, stored file, cleaning operation, query, EDA result, visualization, dashboard, report, and job carries `workspace_id`.
- **Single Rule Everywhere:** A user may read, modify, or delete a resource **if and only if** `resource.workspace_id == current_workspace.id` (verified inside backend services/repositories).

---

## 2. Request Enforcement Flow

```mermaid
flowchart TD
    R["Incoming Request via Next.js Gateway (Supabase Access Token)"] --> A{"Valid, non-revoked Supabase Access Token?"}
    A -- No --> E401["Return 401 Unauthorized"]
    A -- Yes --> W["Resolve current_user & current_workspace in FastAPI"]
    W --> Q["Query Resource WHERE id = :id AND workspace_id = :current_workspace_id"]
    Q --> F{"Record found?"}
    F -- No --> E404["Return 404 Not Found (Prevents ID Existence Leakage)"]
    F -- Yes --> P["Verify Parent Chain Consistency (e.g. dataset.project_id belongs to workspace)"]
    P --> OK["Execute Service Action"]
```

---

## 3. Anti-IDOR Engineering Rules (`CONFIRMED`)

1. **Never trust client-supplied `user_id` or `workspace_id`:** Always derive `current_user` and `current_workspace` from the verified Supabase access token (forwarded by the Next.js SSR gateway) and server-side workspace lookup in FastAPI.
2. **Scoped Repository Queries:** Repository methods must require `workspace_id: UUID` as a mandatory parameter (`get_dataset(db, workspace_id, dataset_id)`) rather than `get_dataset(db, dataset_id)`.
3. **File Download Protection:** Never serve `/storage/...` directly as a static public folder! Every file or report export streams through an authenticated FastAPI endpoint (or short-lived signed S3 URL generated *after* ownership verification).
4. **SQL Lab Scoping:** DuckDB views registered for a SQL run include **only** dataset versions belonging to the user's authorized project inside `current_workspace.id`.

### Supabase RLS & FastAPI Authorization Details (`CONFIRMED` — `DEC-005`)
- FastAPI enforces `ADR-006` application-level ownership checks on every API request after verifying the Supabase ES256 access token and app-managed revocation state (`CONFIRMED`).
- **Strict PostgREST RLS Deny-All (`CONFIRMED`):** Row Level Security (`RLS`) is enabled on every `public.*` application table with zero permissive policies for `anon` or `authenticated` PostgREST clients—blocking all direct browser/PostgREST reads and writes completely and routing all application data operations strictly through Next.js SSR Gateway → FastAPI (`DATABASE_URL`).

---

## 4. Future Extensibility (`DEFERRED`)

If organization/team workspaces are ever approved in a future post-V4 milestone, `authorize(user, workspace, required_permission)` can be expanded at the service boundary to check membership roles without rewriting frontend ownership assumptions or database tenant keys (`workspace_id`).

---

## Related Documents

- [Authentication Design](./AUTHENTICATION_DESIGN.md)
- [Database Design](../04-database-and-data/DATABASE_DESIGN.md)
- [Testing Strategy](../09-quality-and-planning/TESTING_STRATEGY.md)
