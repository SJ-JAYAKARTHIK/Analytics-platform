# Exploratory Data Analysis (EDA) Engine

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Version 3 Scope) / `PROPOSED` (Statistical Methods & Summary Rules)  

---

## Simple Explanation

When you open a brand-new dataset, **Exploratory Data Analysis (EDA)** acts like an automatic medical check-up for your data. It calculates averages, spreads, missing counts, unusual spikes (outliers), and how columns move together (correlations)—and translates those numbers into plain-English takeaways so beginners understand what is happening in their dataset.

---

## 1. Supported Capabilities (`Version 3` — `CONFIRMED`)

1. **Descriptive Statistics (Numeric Columns):**
   - Total count (`N`), non-null count, missing count & percentage.
   - Mean, median, mode, standard deviation, variance, min, max, Q1 (25th), Q3 (75th), IQR, skewness.
2. **Categorical Summaries (String / Boolean Columns):**
   - Non-null count, missing count & %, unique cardinality, top-K most frequent values + "Other" bucket, mode.
3. **Distribution Analysis:**
   - Numeric histograms (Freedman-Diaconis or Sturges binning `PROPOSED`) and box plots.
   - Categorical frequency bar counts.
4. **Correlation Analysis:**
   - Pairwise **Pearson** (linear) and **Spearman** (monotonic rank) correlation matrices over numeric columns.
   - Top positive and negative pairs highlighted automatically.
5. **Outlier & Missing-Value Analysis:**
   - IQR rule (`< Q1 - 1.5*IQR` or `> Q3 + 1.5*IQR`) and Z-score (`|z| > 3.0`) counts per numeric column.
   - Per-column missingness ranking and complete-case row percentage.
6. **Automated EDA Summary:**
   - Deterministic, rule-based plain-English findings (no LLM required in V3!).

---

## 2. Automated EDA Summary Rules (`PROPOSED`)

Every summary item cites exact column names, sample size (`N`), and missing-data handling:

| Pattern Detected | Plain-English Insight Generated |
|---|---|
| Missingness `> 20%` | `"Column 'income' is missing 28.4% of values (1,420 of 5,000 rows). Consider imputing or excluding before modeling."` |
| Constant column (`nunique <= 1`) | `"Column 'country' has only 1 unique value across all non-null rows and carries no analytical variance."` |
| High skewness (`|skew| > 1.0`) | `"Column 'order_total' is strongly right-skewed (mean $412 vs. median $145); median is more representative than mean."` |
| Strong correlation (`|r| >= 0.75`) | `"Strong positive Pearson correlation (r = 0.89, n = 4,850 complete pairs) between 'units_sold' and 'revenue'."` |
| Outlier concentration (`> 2%` IQR outliers) | `"Column 'delivery_days' has 164 IQR outliers (3.3%), including values up to 94."` |

---

## 3. Execution & Caching Architecture (`PROPOSED`)

```mermaid
flowchart LR
    U["User Selects Dataset Version"] --> C{"Cached eda_results ready?"}
    C -- Yes --> R["Return Persisted JSONB Results (< 100 ms)"]
    C -- No --> J["Queue Worker Job (Pandas / NumPy / DuckDB)"]
    J --> P["Compute Stats, Correlations, Outliers, Rules"]
    P --> S["Persist in eda_results (dataset_version_id)"]
    S --> R
```

- **Sample Size & Missingness Transparency (`CONFIRMED`):** Every metric card and correlation matrix clearly prints `n` (valid observations used) and states `"Pairwise complete observations used; missing values excluded from statistic."`
- **Wide Dataset Guard (`PROPOSED`):** If a dataset has `> 50` numeric columns, compute correlation matrix on the top `30` non-constant numeric columns by default (or allow user selection) to avoid unreadable `100×100` heatmaps.

---

## Related Documents

- [Data Processing](../04-database-and-data/DATA_PROCESSING.md)
- [Visualization Engine](./VISUALIZATION_ENGINE.md)
- [Reporting Design](./REPORTING_DESIGN.md)
- [Acceptance Criteria](../09-quality-and-planning/ACCEPTANCE_CRITERIA.md)
