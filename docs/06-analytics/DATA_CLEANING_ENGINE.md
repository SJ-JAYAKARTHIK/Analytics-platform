# Data Cleaning Engine

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Version 2 Seven Essential Operations) / `PROPOSED` (Operation Schemas & Preview Mechanics) / `DEFERRED` (Advanced Operations)  

---

## Simple Explanation

Real-world spreadsheets almost always have blank cells, duplicate rows, dates stored as plain text, or extra spaces. The **Data Cleaning Engine** lets users fix these issues safely using guided buttons—showing a **before-and-after comparison** first, saving each applied change as a brand-new dataset version (`v2`, `v3`) without touching the original file, and allowing **Undo/Redo** anytime.

---

## 1. Confirmed Essential Cleaning Operations (`Version 2` — `CONFIRMED`)

Version 2 includes these **seven essential cleaning operations**:

| # | Operation | `operation_type` (`PROPOSED`) | Parameters (`PROPOSED`) | Behavior |
|---|---|---|---|---|
| 1 | **Handle missing values** | `handle_missing` | `column`, `strategy` (`drop_rows`, `drop_column`, `fill_mean`, `fill_median`, `fill_mode`, `fill_constant`, `forward_fill`), `fill_value` | Reports exact affected row count; blocks numeric mean/median on non-numeric columns |
| 2 | **Remove duplicate rows** | `remove_duplicates` | `subset_columns` (optional; default all columns), `keep` (`first`, `last`) | Counts exact duplicate rows found and removes extras |
| 3 | **Change column data types** | `cast_type` | `column`, `target_type` (`integer`, `float`, `string`, `boolean`, `date`, `datetime`), `on_error` (`fail`, `coerce_null`) | Reports exact count of unparseable values before committing |
| 4 | **Rename columns** | `rename_column` | `old_name`, `new_name` | Validates non-empty, non-duplicate column name; updates `sql_identifier` |
| 5 | **Remove unwanted columns** | `remove_columns` | `columns[]` | Validates remaining column count > 0 and removes selected columns cleanly |
| 6 | **Filter rows** | `filter_rows` | `conditions[]` (`column`, `operator`, `value`), `mode` (`keep` \| `remove`) | Evaluates beginner-friendly predicates and removes or retains matching rows |
| 7 | **Clean text values** | `clean_text` | `column`, `actions[]` (`trim`, `collapse_spaces`, `lowercase`, `uppercase`, `titlecase`) | Normalizes whitespace and text casing safely without touching nulls |

### Planned Advanced Cleaning Operations (`DEFERRED` to Later Development)
The following advanced operations remain **preserved in the product vision** for later releases (not permanently excluded):
- **Outlier handling** (`handle_outliers`): IQR / Z-score outlier flagging, filtering, or capping (winsorization).
- **Split columns** (`split_column`): Split string column into multiple columns by delimiter.
- **Merge columns** (`merge_columns`): Concatenate multiple columns with a separator.

---

## 2. Preview-Before-Apply & Commit Flow

```mermaid
flowchart TD
    D["Draft Operation List on Version v1"] --> P["POST /cleaning/preview"]
    P --> S["Run Pipeline on Bounded Sample (e.g., 5,000 rows) + Fast DuckDB Counts"]
    S --> V["UI Displays Before/After Diff, Type Errors, Row Delta"]
    V -- User Edits --> D
    V -- User Confirms --> A["POST /cleaning/apply"]
    A --> W["Worker Applies Deterministic Steps to Full Parquet"]
    W --> V2["Save New Parquet + dataset_versions (v2) + cleaning_operations"]
```

### Why Preview Uses Bounded Sampling + Exact Counts
- Showing instant preview diffs must feel responsive (`< 1 s`).
- The preview engine computes exact impact metrics (`rows_before`, `rows_after`, `nulls_filled`, `parse_failures`) and returns up to `20` changed sample rows comparing **Before** vs. **After** side by side.
- Upon **Apply**, the full transformation runs deterministically to produce the new `dataset_version` Parquet file and refreshes `dataset_columns`.

---

## 3. Undo, Redo & Immutability (`CONFIRMED`)

- Originals (`v1`) are immutable.
- Undo/Redo moves `datasets.active_version_id` backward/forward along `dataset_versions` (see [Data Versioning](../04-database-and-data/DATA_VERSIONING.md)).
- Every operation is stored as structured JSON in `cleaning_operations` so the transformation sequence is transparent, auditable, and reusable for future Version 7 Data Pipelines.

---

## Related Documents

- [Data Versioning](../04-database-and-data/DATA_VERSIONING.md)
- [Data Processing](../04-database-and-data/DATA_PROCESSING.md)
- [UI/UX Specifications](../02-design/UI_UX_SPECIFICATIONS.md)
