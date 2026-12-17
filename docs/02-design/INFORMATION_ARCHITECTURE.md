# Information Architecture

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Navigation Structure) / `PROPOSED` (URL Paths)  

---

## Simple Explanation

**Information architecture** is the map of all pages and menus in our platform. It defines where every feature lives so users always know where to click—and ensures we keep the public marketing website cleanly separated from the logged-in analytics workspace.

---

## 1. Site & Application Structure Diagram

```mermaid
flowchart TD
    ROOT["Analytics Platform"] --> PUB["Public Website"]
    ROOT --> AUTH["Authentication"]
    ROOT --> APP["Main Analytics Application"]

    PUB --> H["Home (/)"]
    PUB --> F["Features (/features)"]
    PUB --> S["Solutions (/solutions)"]
    PUB --> L["Learning Resources (/resources)"]

    AUTH --> SI["Sign In (/auth/sign-in)"]
    AUTH --> SU["Sign Up (/auth/sign-up)"]
    AUTH --> FP["Forgot Password (/auth/forgot-password)"]
    AUTH --> RPW["Reset Password (/auth/reset-password)"]

    APP --> G1["Workspace"]
    APP --> G2["Data Preparation"]
    APP --> G3["Analytics"]
    APP --> G4["Future Intelligence (V5-V7)"]
    APP --> G5["Account"]

    G1 --> OV["Overview (/app/overview)"]
    G1 --> PJ["Projects (/app/projects)"]
    G1 --> DS["Datasets (/app/datasets)"]

    G2 --> CL["Data Cleaning (/app/cleaning)"]
    G2 --> SQ["SQL Lab (/app/sql-lab)"]

    G3 --> ED["Explore Data / EDA (/app/eda)"]
    G3 --> VZ["Visualization Studio (/app/visualizations)"]
    G3 --> DB["Dashboards (/app/dashboards)"]
    G3 --> RP["Reports (/app/reports)"]

    G4 --> AI["AI Data Analyst - V5 (/app/ai-analyst)"]
    G4 --> ML["Machine Learning Lab - V6 (/app/ml-lab)"]
    G4 --> PL["Data Pipelines - V7 (/app/pipelines)"]

    G5 --> ST["User Settings (/app/settings)"]
```

---

## 2. Public Website Navigation (`CONFIRMED`)

Top bar links on public pages:
1. **Home** (`/`)
2. **Features** (`/features`)
3. **Solutions** (`/solutions`)
4. **Learning Resources** (`/resources`)
5. **Sign In** (`/auth/sign-in`) & **Get Started / Sign Up** (`/auth/sign-up`)

> [!IMPORTANT]
> There is **NO Pricing link or `/pricing` route** (`CONFIRMED`).

---

## 3. Authenticated Application Sidebar (`CONFIRMED`)

The application shell uses a collapsible left sidebar (`248px` expanded / `72px` collapsed) and a `64px` top bar.

### Sidebar Groups

| Group | Navigation Item | Release Version | Route (`PROPOSED`) |
|---|---|---|---|
| **Workspace** | Overview | `V1` | `/app/overview` |
| **Workspace** | Projects | `V1` | `/app/projects` |
| **Workspace** | Datasets | `V1` | `/app/datasets` |
| **Data Preparation** | Data Cleaning | `V2` | `/app/cleaning` |
| **Data Preparation** | SQL Lab | `V2` | `/app/sql-lab` |
| **Analytics** | Explore Data (EDA) | `V3` | `/app/eda` |
| **Analytics** | Visualization Studio | `V3` | `/app/visualizations` |
| **Analytics** | Dashboards | `V4` | `/app/dashboards` |
| **Analytics** | Reports | `V4` | `/app/reports` |
| **Future Intelligence** *(hidden or clearly tagged until released)* | AI Data Analyst | `V5 (Future)` | `/app/ai-analyst` |
| **Future Intelligence** | Machine Learning Lab | `V6 (Future)` | `/app/ml-lab` |
| **Future Intelligence** | Data Pipelines | `V7 (Future)` | `/app/pipelines` |
| **Bottom Utility** | User Settings *(Profile, Change Password, Active Sessions, Recovery/Deletion, Preferences, Theme, Sign Out)* | `V1` | `/app/settings` |

> [!NOTE]
> **Gradual Feature & Navigation Introduction (`CONFIRMED`):** Future modules (`V5–V7`) and later-stage core modules (`V2–V4`) remain fully documented in the product scope and roadmap—they are **never** removed from the product plan. Navigation sections are introduced gradually as their implementation stage approaches. Never create unfinished functional pages or misleading active controls for unimplemented modules.

### Top Bar Contents (`64px`)
- Left: Sidebar collapse toggle button + active page breadcrumb / active Project context selector.
- Right: Quick primary actions (`New Project` or `Upload Dataset`) + User profile menu (links to **User Settings** and **Sign Out**).

---

## 4. Deep-Linking & Context Rules (`PROPOSED`)

- Project detail route: `/app/projects/[projectId]` shows datasets, queries, charts, dashboards, and reports belonging to that project.
- Dataset detail route: `/app/datasets/[datasetId]` shows schema, version selector (`v1`, `v2`, ...), paginated preview, and quick buttons (`Clean Data`, `Query in SQL Lab`, `Run EDA`, `Create Chart`).
- Dashboard view/edit route: `/app/dashboards/[dashboardId]`.
- Switching projects or datasets updates URL query params (e.g., `?projectId=...&datasetId=...&versionId=...`) so users can refresh or bookmark views safely (still verified server-side for ownership!).

---

## Related Documents

- [Design System](./DESIGN_SYSTEM.md)
- [UI/UX Specifications](./UI_UX_SPECIFICATIONS.md)
- [Feature Catalogue](../01-product/FEATURE_CATALOGUE.md)
- [Frontend Architecture](../03-architecture/FRONTEND_ARCHITECTURE.md)
