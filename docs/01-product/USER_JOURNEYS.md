# User Journeys

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Core Workflows)  

---

## Simple Explanation

**User journeys** trace the exact step-by-step path a person takes inside the app to finish a real task—like signing up, uploading a file, fixing messy rows, or exporting a report. Mapping these paths early ensures there are no dead ends, confusing screens, or missing feedback messages.

---

## 1. End-to-End Platform Journey

```mermaid
flowchart LR
    S["Public Site & Sign Up"] --> O["Overview (Empty State)"]
    O --> P["Create Project"]
    P --> U["Upload CSV / Excel / JSON"]
    U --> V["Inspect Schema & Preview"]
    V --> C["Clean Data (Creates v2)"]
    C --> Q["Query in SQL Lab"]
    C --> E["Explore Data (EDA)"]
    Q --> Z["Build Charts (Viz Studio)"]
    E --> Z
    Z --> D["Assemble Dashboard"]
    D --> R["Export PDF / Excel / CSV Report"]
```

---

## 2. Detailed Core Journeys

### Journey 1: First-Time Onboarding & Dataset Upload (`Version 1`)
- **Actor:** New user (e.g., Aarav, Student)
- **Precondition:** Unauthenticated visitor on Home page (`/`)
- **Steps:**
  1. Visitor clicks **Sign Up** on Home or Features page.
  2. Enters name, email, and password (`12+` characters; passphrases of `>= 128` characters supported); submits form (email verification on sign-up is `DEFERRED` until an email delivery service is configured).
  3. Next.js SSR + Supabase Auth creates user account, Supabase PostgreSQL provisions personal workspace and preferences, establishes secure SSR cookie session, and redirects to `/app/overview`.
  4. Overview displays a friendly **empty state** ("0 Projects, 0 Datasets — Create your first project to begin").
  5. User clicks **New Project**, enters name `"Retail Sales Analysis"` and objective `"Understand monthly revenue trends"`, and saves.
  6. Inside the project (or via **Upload Dataset**), user drops `sales_2025.csv` into the upload zone.
  7. Frontend shows upload progress bar; backend validates file, stores immutable `v1` original, and queues profiling job.
  8. Status transitions cleanly across canonical states (`uploaded` → `queued` → `processing` → `ready`, or `failed` on error; shown in UI with friendly labels such as `Uploaded → Processing → Ready`).
  9. User clicks the dataset to inspect the paginated data preview and auto-detected column types.
- **Error Recovery:** If the uploaded file exceeds the size limit or has corrupt CSV encoding, the UI displays a clear inline error explaining why and offers a retry without losing the project.

---

### Journey 2: Non-Destructive Data Cleaning (`Version 2`)
- **Actor:** Analyst (e.g., Maya)
- **Precondition:** Dataset `v1` is in `ready` state with 420 missing values in `price` and 15 duplicate rows.
- **Steps:**
  1. User opens **Data Cleaning** and selects `"Retail Sales Analysis" -> sales_2025 (v1)`.
  2. Platform highlights quality warnings: `price: 420 missing (4.2%)`, `15 exact duplicate rows`, `order_date: detected as string`.
  3. User adds step: *Cast `order_date` from string to date*; clicks **Preview Changes**.
  4. UI renders a **Before vs. After** comparison showing `0 parse errors` (or highlighting any unparseable rows).
  5. User adds step: *Fill missing `price` with median* and *Remove exact duplicates*.
  6. User clicks **Apply & Save Version** → Backend creates immutable `v2` derived dataset and records operations in `cleaning_operations`.
  7. User realizes they want to keep raw rows for a specific check, clicks **Undo** (or switches back to `v1` in version selector) without losing original data.

---

### Journey 3: SQL Exploration & Query Saving (`Version 2`)
- **Actor:** Student or Analyst
- **Steps:**
  1. User navigates to **SQL Lab**.
  2. Left schema explorer lists project datasets and columns (e.g., `sales_2025_v2`).
  3. User writes a `SELECT` query grouping revenue by region and month and clicks **Run Query**.
  4. Backend validates read-only SQL, runs DuckDB in an isolated worker context with a timeout, and returns paginated rows + execution time (`142 ms`).
  5. User clicks **Save Query**, names it `"Monthly Revenue by Region"`, and optionally clicks **Export CSV**.
  6. Previous runs remain accessible in the **Query History** tab.

---

### Journey 4: Automated EDA & Visualization Creation (`Version 3`)
- **Actor:** Data Scientist or Business Professional
- **Steps:**
  1. User opens **Explore Data (EDA)** and selects `sales_2025 (v2)`.
  2. Views summary metrics (mean, median, std dev, quartiles, missingness) and Automated EDA Summary highlights (e.g., `"Revenue is right-skewed; 12 outliers detected above $4,200"`).
  3. Inspects correlation heatmap between `discount`, `quantity`, and `revenue`.
  4. Clicks **Create Chart** (or opens **Visualization Studio**).
  5. Selects **Line Chart**, X-axis `order_month`, Y-axis `SUM(revenue)`, Group by `region`.
  6. Customizes chart title, axis labels, and colors; tests interactive hover tooltips.
  7. Saves visualization as `"Revenue Trend by Region"` and exports a PNG image.

---

### Journey 5: Dashboard Assembly & Report Export (`Version 4`)
- **Actor:** Business Analyst
- **Steps:**
  1. User opens **Dashboards** → clicks **New Dashboard** (`"Q4 Sales Executive View"`).
  2. Adds two **KPI Cards** (`Total Revenue`, `Average Order Value`) and three saved charts from Visualization Studio.
  3. Resizes and arranges widgets on the grid; adds an interactive `region` filter at the top.
  4. Changes the filter to `"West"` and verifies connected charts and KPI cards refresh from real backend data; saves dashboard.
  5. Navigates to **Reports**, selects `"Q4 Sales Executive View"` + EDA summary from `sales_2025 (v2)`.
  6. Generates and downloads a **PDF Report** and an **Excel workbook** containing summary stats and filtered data.

---

### Journey 6: Password, Session & Account Recovery (`Version 1`)
- **Actor:** User managing account security or recovering access
- **Steps (Lost-Password / Lost-Email Recovery):**
  1. Clicks **Forgot Password?** on `/auth/sign-in` (or opens recovery options in **User Settings** from a trusted authenticated device).
  2. Uses **normal email recovery** (submitting email for a neutral non-enumerating confirmation and recovery link) or **trusted authenticated-device recovery** when email access is lost (with **future manual support-assisted recovery** planned as `DEFERRED`).
  3. Sets a strong password (`12+` chars, `>= 128` chars supported) and receives a security notification.
- **Steps (Password Change & Active Sessions in User Settings):**
  1. In `/app/settings`, user changes password by entering their **current password** and new password; Supabase Auth updates the hash, **all other active sessions are revoked while the current session is safely preserved**, and a security notification is sent.
  2. In **Active Sessions**, user can inspect signed-in sessions, revoke an individual session, or **sign out all other devices**.
  3. If the user requests **Account Deletion**, the account enters a **30-day recovery period** before permanent purge.

---

## Related Documents

- [Feature Catalogue](./FEATURE_CATALOGUE.md)
- [Information Architecture](../02-design/INFORMATION_ARCHITECTURE.md)
- [UI/UX Specifications](../02-design/UI_UX_SPECIFICATIONS.md)
- [Acceptance Criteria](../09-quality-and-planning/ACCEPTANCE_CRITERIA.md)
