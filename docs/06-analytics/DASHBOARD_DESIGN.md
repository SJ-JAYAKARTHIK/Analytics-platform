# Dashboard Design

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Version 4 Scope) / `PROPOSED` (Grid & Filter Architecture)  

---

## Simple Explanation

While **Visualization Studio** builds one chart at a time, **Dashboards** let users pin multiple KPI number cards and saved charts onto one interactive board—arranging and resizing them cleanly and adding top-level filters (like choosing a specific year or product category) that update every chart at once.

---

## 1. Confirmed Capabilities (`Version 4`)

- Create, rename, edit, save, and reopen dashboards inside a project.
- Add **multiple saved visualizations** from Visualization Studio.
- Add **KPI summary cards** (computed metric + label + optional aggregation/format).
- **Arrange and resize** widgets on a clean 12-column responsive grid (`PROPOSED`).
- **Interactive global filters** (category multi-select, date range, numeric range) that dynamically re-query connected widgets.

---

## 2. Widget & Filter Architecture (`PROPOSED`)

```mermaid
flowchart TD
    F["Dashboard Global Filter Bar (e.g., region='West', year=2025)"] --> API["POST /api/v1/dashboards/{id}/query"]
    API --> AUTH["Verify Ownership of Dashboard + Underlying Datasets/Queries"]
    AUTH --> W1["KPI Card 1 (DuckDB Aggregated Scalar)"]
    AUTH --> W2["Chart Widget 1 (Visualization Config + Injected WHERE Filters)"]
    AUTH --> W3["Chart Widget 2 (Visualization Config + Injected WHERE Filters)"]
    W1 & W2 & W3 --> UI["Dashboard Grid Renders Synchronized Results"]
```

### Filter Safety Rules
- Filters are represented as structured JSON predicates (`{ column, operator, value }`), **never** raw user-typed SQL fragments.
- Backend validates column existence and type on each target widget before generating parameterized DuckDB queries.
- If a filter column does not apply to a specific widget's dataset, that widget displays a subtle badge (`"Filter not applicable"`) rather than failing the whole dashboard.

---

## 3. Grid Layout Persistence (`PROPOSED`)

- Desktop canvas uses a **12-column grid** (`grid_x: 0..11`, `grid_w: 2..12`, `grid_y`, `grid_h`) persisted in `dashboard_components`.
- Recommended library: `react-grid-layout` (`PROPOSED`) in **Edit Mode**; static CSS grid in **View Mode** and single-column vertical flow on mobile (`< 768px`).
- All chart widgets inside dashboards share the exact same responsive `<PlotlyChart />` component.

---

## Related Documents

- [Visualization Engine](./VISUALIZATION_ENGINE.md)
- [Responsive Design](../02-design/RESPONSIVE_DESIGN.md)
- [Database Design](../04-database-and-data/DATABASE_DESIGN.md)
- [Reporting Design](./REPORTING_DESIGN.md)
