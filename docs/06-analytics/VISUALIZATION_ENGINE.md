# Visualization Engine

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Plotly + 9 Chart Types in Version 3) / `PROPOSED` (Aggregation, Binning & Export)  

---

## Simple Explanation

The **Visualization Engine** turns table columns or SQL results into interactive charts using **Plotly**. Instead of dumping raw rows into the browser and making the browser calculate totals (which would lag on large datasets), our backend pre-aggregates the chart series first and sends only the summary points to Plotly.

---

## 1. Confirmed Chart Types (`Version 3` — `CONFIRMED`)

All **nine chart types** are in approved Version 3 scope. Keep the builder beginner-friendly (plain-English guidance and sensible defaults); development may proceed incrementally across these nine types:

| # | Chart Type | `chart_type` (`PROPOSED`) | Required Axes / Inputs | Recommended Use Case | Aggregation / Sampling (`PROPOSED`) |
|---|---|---|---|---|---|
| 1 | **Bar Chart** | `bar` | `x` (category), `y` (numeric or row count), optional `color_by` | Comparing values across categories | `SUM`, `AVG`, `COUNT`, `MIN`, `MAX` |
| 2 | **Line Chart** | `line` | `x` (date/ordered numeric), `y` (numeric), optional `color_by` | Trends over time | `SUM`, `AVG`, `COUNT` |
| 3 | **Pie Chart** | `pie` | `label` (category), `value` (numeric/count) | Part-to-whole shares (auto-group top 8 + `"Other"` `PROPOSED`) | `SUM`, `COUNT` |
| 4 | **Scatter Plot** | `scatter` | `x` (numeric), `y` (numeric), optional `color_by`, `size_by` | Relationships and clusters between two numeric variables | Raw points (capped e.g. `5,000` sampled points `PROPOSED` with notice) |
| 5 | **Histogram** | `histogram` | `x` (numeric), optional `nbins` | Value distribution & spread | Server-side bin counts (`PROPOSED`) |
| 6 | **Donut Chart** | `donut` | `label` (category), `value` (numeric/count) | Part-to-whole shares with center total/label space (auto-group top 8 + `"Other"` `PROPOSED`) | `SUM`, `COUNT` |
| 7 | **Area Chart** | `area` | `x` (date/ordered numeric), `y` (numeric), optional `color_by`, `stacked` | Cumulative or volume trends over time | `SUM`, `AVG`, `COUNT` |
| 8 | **Box Plot** | `box_plot` | `y` (numeric), optional `x` (category) | Comparing median, quartiles (IQR), and outliers across groups | Server-side quartile/whisker summary (`PROPOSED`) |
| 9 | **Heatmap** | `heatmap` | `x` (category/bin), `y` (category/bin), `z` (numeric metric or correlation) | Intensity across two dimensions or correlation matrix | Server-side 2D pivot aggregation (`SUM`, `AVG`, `COUNT`) or correlation (`PROPOSED`) |

### 1.1 Beginner-Friendly Chart Selection Guide (`CONFIRMED` V3 Scope / `PROPOSED` Recommendation Rules)

To keep Visualization Studio easy for beginners while preserving all nine Version 3 chart types, the interface provides plain-English guidance alongside each option:

| Chart Type | What It Is Useful For | Suitable Column Types | Example Question It Answers | Common Mistakes / Limitations |
|---|---|---|---|---|
| **Bar** | Comparing totals or averages across distinct categories | `x`: Category (`string` / `boolean`), `y`: Numeric (or row count) | *"Which region had the highest total sales?"* | Too many categories (e.g., 50+ bars) become hard to read—use sorting and a Top-N limit. |
| **Line** | Showing how a metric rises or falls continuously over time | `x`: Date / Datetime / Ordered numeric, `y`: Numeric | *"How did monthly revenue change from Jan to Dec?"* | Avoid using Line charts for unordered categories (like countries), which falsely imply a sequence. |
| **Pie** | Showing simple part-to-whole percentages of one total | `label`: Low-cardinality category, `value`: Non-negative numeric or count | *"What share of orders came from each payment method?"* | Cluttered with > 6–8 slices (auto-group small slices into `"Other"`); cannot show negative values. |
| **Scatter** | Examining relationships, trends, or clusters between two numbers | `x`: Numeric, `y`: Numeric (optional `color_by` category) | *"Does higher discount correspond to higher order quantity?"* | Overplotting on huge datasets—sampled safely at `5,000` points with a notice; correlation does not prove causation. |
| **Histogram** | Understanding the distribution, spread, and skew of one numeric column | `x`: Numeric (single variable) | *"How are customer ages or order amounts distributed?"* | Confusing with a Bar chart—Histograms group continuous numbers into bins; extreme outliers can compress bins. |
| **Donut** | Showing part-to-whole shares with space in the center for a total/summary | `label`: Low-cardinality category, `value`: Non-negative numeric or count | *"What percentage of total revenue comes from top product lines?"* | Same slice-count limit as Pie (`<= 8` main categories) and unsuitable for negative values. |
| **Area** | Highlighting volume or cumulative change over time across series | `x`: Date / Datetime / Ordered numeric, `y`: Numeric | *"How much total volume did each channel add over the year?"* | Stacked areas with many overlapping series can hide middle trends; avoid unordered categories. |
| **Box Plot** | Comparing median, spread (IQR), and extreme outliers across groups | `y`: Numeric, optional `x`: Category | *"How do delivery times and outliers compare across warehouses?"* | Less familiar to complete beginners—show brief plain-English tooltips explaining median, IQR, and whiskers. |
| **Heatmap** | Spotting high/low intensity across two dimensions or a correlation grid | `x`: Category/bin, `y`: Category/bin, `z`: Numeric metric | *"Which day-of-week and hour combinations have peak orders?"* | Hard to read if `x` or `y` has dozens of unique labels; needs clear color scale legend. |

#### How Chart Recommendations Work (`PROPOSED` UX Rule)
- **Guide, never force:** Recommendations appear as subtle `"Recommended"` badges or helper hints when the user selects columns—the Visualization Studio **never** automatically switches the user's chosen chart type without explicit user action.
- **Column-type recommendation hints:**
  - **1 Numeric column selected:** Suggest **Histogram** (or **Box Plot** to inspect spread/outliers).
  - **1 Category + 1 Numeric column:** Suggest **Bar** (or **Pie** / **Donut** when category count is small and values are non-negative; **Box Plot** to compare group spreads).
  - **1 Date/Datetime + 1 Numeric column:** Suggest **Line** (or **Area** to emphasize cumulative/volume change).
  - **2 Numeric columns:** Suggest **Scatter** to inspect their relationship.
  - **2 Category columns + 1 Numeric column:** Suggest **Heatmap** (or grouped **Bar**).

---

## 2. Declarative Chart Specification (`chart_config` JSONB)

Saved visualizations store a structured configuration rather than bloated Plotly HTML dumps:

```json
{
  "chart_type": "bar",
  "x_column": "region",
  "y_column": "revenue",
  "aggregation": "sum",
  "group_by": "category",
  "sort_by": "y_desc",
  "limit": 20,
  "title": "Revenue by Region and Category",
  "x_label": "Sales Region",
  "y_label": "Total Revenue ($)",
  "show_legend": true,
  "palette": "default_analytics"
}
```

### Why Server-Side Aggregation Matters
- If a dataset has `500,000` rows across `4` regions, server-side DuckDB/Pandas computes `4` aggregated summary rows (`< 50 ms`) and sends 4 points to Plotly instead of 500,000 rows over HTTP!
- For **Scatter Plots** on large datasets (`> 5,000` rows), sample deterministically and display a clear caption: `"Showing a representative 5,000-row sample of 120,000 rows."`

---

## 3. Styling, Accessibility & Export (`CONFIRMED`)

- **Palette & Fonts:** Plotly layout defaults inject `Inter` typography, subtle gridlines, surface background matching the active Light or Dark theme tokens from [Design System](../02-design/DESIGN_SYSTEM.md), and the accessible color palette.
- **Interactivity:** Hover tooltips, zoom/pan, reset axes, and legend click filtering.
- **Export (`Version 3`):** Export charts as **PNG** and **SVG** via Plotly's client export (`Plotly.toImage`) or server-side Kaleido rendering (`PROPOSED` for Version 4 PDF reports).

---

## Related Documents

- [Design System](../02-design/DESIGN_SYSTEM.md)
- [Dashboard Design](./DASHBOARD_DESIGN.md)
- [Reporting Design](./REPORTING_DESIGN.md)
- [Frontend Architecture](../03-architecture/FRONTEND_ARCHITECTURE.md)
