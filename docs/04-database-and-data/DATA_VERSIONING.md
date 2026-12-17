# Data Versioning Design

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Preserve Originals + Versioned Modifications) / `PROPOSED` (Linear Undo/Redo Stack)  

---

## Simple Explanation

In Excel, if you delete rows or replace missing values and save the file, the original data is gone forever. **Data versioning** works like "Save As" automatically: your uploaded file (`v1`) stays locked and untouched forever. Every time you apply a cleaning step, the platform saves a new snapshot (`v2`, `v3`, ...) and remembers exactly what changed, so you can compare before-and-after or hit **Undo** anytime.

---

## 1. Core Versioning Guarantees (`CONFIRMED`)

1. **Original Immutability:** `original_file_id` on `datasets` and `v1` (`is_original = true`) are **never** overwritten or modified in place.
2. **Versioned Derived Artifacts:** Every committed cleaning batch produces a new row in `dataset_versions` (`version_number = N + 1`) backed by its own `analytical_parquet` file in `stored_files`.
3. **Traceable Lineage:** Each version references `parent_version_id` and is linked from `cleaning_operations` recording exact parameters and row/column impact.
4. **Reproducibility:** Dashboards, EDA results, and Reports record the exact `dataset_version_id` they were computed from.

---

## 2. Linear Versioning & Undo/Redo Model (`PROPOSED`)

```mermaid
stateDiagram-v2
    [*] --> v1: Upload Original (active)
    v1 --> v2: Clean Step 1 (active)
    v2 --> v3: Clean Step 2 (active)
    v3 --> v2: Undo (v3 marked is_undone=true)
    v2 --> v3: Redo (v3 marked is_undone=false)
    v2 --> v4: New Clean Step (truncates undone v3 branch)
```

### How Undo and Redo Work
- Each `dataset` has an `active_version_id`.
- **Apply Cleaning:** Creates `v(N+1)` pointing `parent_version_id` to current `active_version_id`, sets `datasets.active_version_id = v(N+1)`, and marks any previously undone future versions as superseded (archived/pruned).
- **Undo:** Moves `datasets.active_version_id` back to `current.parent_version_id` and sets `current.is_undone = true` (never below `v1`). Instant operation—no recomputation required!
- **Redo:** Finds child version with `is_undone = true` along the linear chain, sets `is_undone = false`, and updates `datasets.active_version_id`.

### Draft vs. Committed Operations
- Inside **Data Cleaning**, users can chain multiple edits in a **draft pipeline** and click **Preview Changes** before committing.
- Only when the user clicks **Apply Changes** is a new `dataset_version` materialized in storage, avoiding wasted Parquet files on exploratory tweaks.

---

## 3. Version Comparison & Lineage Display

Every version exposes:
- Version label (`v1 (Original)`, `v2`, `v3`).
- Row delta & column delta compared to parent (`-15 duplicate rows`, `-2 unwanted columns`).
- Timestamp & summary of operations applied (`cleaning_operations`).
- Version-specific ingestion and processing provenance (`dataset_versions.ingestion_metadata` `PROPOSED` for `v1` parsing details such as `selected_sheet`, encoding, null-marker counts, and warnings—while dataset-level identity like `source_format` and `original_filename` stays on `datasets` and `stored_files` without duplication).

---

## Related Documents

- [Database Design](./DATABASE_DESIGN.md)
- [Data Cleaning Engine](../06-analytics/DATA_CLEANING_ENGINE.md)
- [Data Lifecycle](./DATA_LIFECYCLE.md)
