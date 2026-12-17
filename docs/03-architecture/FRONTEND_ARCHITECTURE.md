# Frontend Architecture

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Stack & `src/` Layout) / `PROPOSED` (State & Client Patterns)  

---

## Simple Explanation

The **frontend** is the part of the website that runs in the user's browser. Using **Next.js, React, TypeScript, and Tailwind CSS** inside a `src/` folder keeps pages fast, catches data-type bugs before code runs, and lets us reuse shared components like buttons, tables, and charts across every screen.

---

## 1. Confirmed Frontend Stack (`CONFIRMED`)

- **Framework:** Next.js (App Router)
- **UI Library:** React
- **Language:** TypeScript (strict mode `PROPOSED`)
- **Styling:** Tailwind CSS (configured with [Design System](../02-design/DESIGN_SYSTEM.md) tokens)
- **Linting:** ESLint (`next/core-web-vitals` + TypeScript rules)
- **Source Root:** `frontend/src/` directory structure (`CONFIRMED`)
- **Charts:** Plotly (`plotly.js` / `react-plotly.js`, dynamically imported with `ssr: false`)
- **Icons:** Lucide React (`PROPOSED`)

---

## 2. Proposed `frontend/src/` Directory Structure (`PROPOSED`)

```text
frontend/
├── public/                     # Static assets (icons, non-sensitive images)
├── src/
│   ├── app/                    # Next.js App Router pages & layouts
│   │   ├── (public)/           # Home, Features, Solutions, Learning Resources
│   │   ├── (auth)/             # Sign In, Sign Up, Forgot/Reset Password
│   │   ├── (app)/              # Authenticated App Shell (sidebar + top bar)
│   │   │   ├── overview/
│   │   │   ├── projects/
│   │   │   ├── datasets/
│   │   │   ├── cleaning/       # Version 2
│   │   │   ├── sql-lab/        # Version 2
│   │   │   ├── eda/            # Version 3
│   │   │   ├── visualizations/ # Version 3
│   │   │   ├── dashboards/     # Version 4
│   │   │   ├── reports/        # Version 4
│   │   │   └── settings/
│   │   ├── layout.tsx          # Root fonts (Inter, JetBrains Mono) & metadata
│   │   └── globals.css         # Tailwind & CSS design tokens
│   ├── components/
│   │   ├── ui/                 # Reusable primitives (Button, Card, Modal, Badge, Table, EmptyState)
│   │   ├── layout/             # AppSidebar, TopNav, PublicHeader, PublicFooter
│   │   └── charts/             # Reusable PlotlyChart wrapper (SSR-safe + responsive resize)
│   ├── features/               # Domain-specific UI modules (datasets, cleaning, sql, eda, etc.)
│   ├── lib/
│   │   ├── api/                # Typed gateway fetch wrapper, error parser, domain API clients
│   │   ├── auth/               # Supabase SSR client/middleware, session refresh, route guards
│   │   └── utils/              # Formatting (numbers, bytes, dates), validators
│   └── types/                  # Shared TypeScript interfaces matching backend Pydantic schemas
├── package.json
├── tsconfig.json
└── eslint.config.mjs
```

---

## 3. Key Frontend Engineering Patterns (`PROPOSED`)

### 3.1 Server vs. Client Components
- **Public marketing & Learning Resources pages:** Server Components by default for fast initial load and clean SEO.
- **Authenticated analytical workspace (`/app/*`):** Thin Server Component route shells + interactive Client Components (`"use client"`) for file uploaders, SQL editors, paginated grids, and Plotly canvases.

### 3.2 Supabase SSR Session & Next.js Gateway (`CONFIRMED` Architecture / `PROPOSED` Client Patterns)
- **Supabase SSR Integration (`CONFIRMED` — `ADR-002.1`):** Next.js manages authentication state through Supabase SSR integration (`@supabase/ssr`), secure cookies, and automatic server/middleware session refresh. Access/refresh tokens are **never** stored in browser `localStorage`.
- **Next.js Gateway to FastAPI (`CONFIRMED` — `ADR-002.1`):** Browser components call Next.js gateway routes/server actions (`credentials: "include"` / same-origin SSR cookies). Next.js forwards authenticated requests with the verified Supabase access token to FastAPI, which validates the token and enforces workspace ownership (`ADR-006`).
- Centralized `apiClient` handles:
  - Standard JSON error normalization matching backend error envelopes (`code`, `message`, `details`, `request_id`).
  - Automatic `401 Unauthorized` handling redirecting cleanly to `/auth/sign-in`.
- **Zero direct secrets:** Never expose `SUPABASE_SERVICE_ROLE_KEY`, database credentials, or backend secrets in client bundles (`NEXT_PUBLIC_*`).

### 3.3 Server State & Caching
- Use **TanStack Query (React Query)** (`PROPOSED`) or clean typed hooks for:
  - Automatic polling of `analysis_jobs` (`queued` / `running`) every 1.5–2 seconds until a terminal status (`succeeded`, `failed`, or `cancelled`) is reached (and dataset reaches `ready` or `failed`).
  - Clean loading, error, and retry states on every data fetch.
  - Cache invalidation after mutations (e.g., uploading a dataset invalidates Overview counts and Project dataset list).

### 3.4 Plotly Integration (`SSR: False` + Responsive)
- Plotly relies on browser `window` / DOM APIs, so chart components must load via `next/dynamic(..., { ssr: false })` with a skeleton card fallback.
- Wrap Plotly in a single shared `<PlotlyChart />` component using our confirmed color palette (and active `Light` / `Dark` / `System` theme preference from User Settings), `Inter` font, `responsive: true`, and `ResizeObserver` so charts smoothly reflow when the `248px ↔ 72px` sidebar toggles.

### 3.5 SQL Editor Integration (`Version 2`)
- Use **CodeMirror 6** (`@uiw/react-codemirror` with `@codemirror/lang-sql`) (`PROPOSED` — lighter than Monaco, pairs cleanly with `JetBrains Mono`) for syntax highlighting, line numbers, keyboard shortcuts (`Ctrl/Cmd+Enter`), and table/column autocomplete.

---

## 4. Security & Performance Guardrails

- **No raw HTML injection:** Never render untrusted dataset strings or CSV cell values with `dangerouslySetInnerHTML`.
- **Paginated rendering:** Never fetch or render >100–200 rows at once in browser DOM tables; rely on server-side pagination.
- **Client validation is UX only:** Form checks improve speed, while all security and data limits are re-enforced by FastAPI.

---

## Related Documents

- [Design System](../02-design/DESIGN_SYSTEM.md)
- [Information Architecture](../02-design/INFORMATION_ARCHITECTURE.md)
- [API Design](./API_DESIGN.md)
- [Backend Architecture](./BACKEND_ARCHITECTURE.md)
