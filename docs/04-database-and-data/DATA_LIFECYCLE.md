# Data Lifecycle & Retention

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Original Preservation) / `PROPOSED` (Retention & Deletion Mechanics)  

---

## Simple Explanation

Every file and analysis result goes through a life cycle: it is uploaded, analyzed, cleaned, queried, and eventually either kept long-term or deleted by the user. **Data lifecycle rules** define how long temporary files live, what happens when a user deletes a project or account, and how we prevent orphan files from filling up storage forever.

---

## 1. Lifecycle Stages

```mermaid
flowchart LR
    I["Ingested (Original + v1 Parquet)"] --> A["Active Analysis (Cleaning, SQL, EDA, Charts)"]
    A --> R["Archived Project (Read-accessible, Hidden from Active List)"]
    A --> D["User Deletes Dataset / Project / Account"]
    R --> D
    D --> P["30-Day Account Recovery Window (or Immediate Dataset/Project Tombstone)"]
    P --> G["Async Storage & DB Garbage Collection (S3 / Local Files + Supabase Deleted)"]
```

---

## 2. Retention Rules by Data Category (`PROPOSED` / `PENDING` Final Policy)

| Artifact Type | Lifecycle Rule (`PROPOSED`) | Rationale |
|---|---|---|
| **Original Uploads (`original_upload`)** | Retained as long as parent `dataset` exists; never overwritten | Guarantees reproducibility & data safety |
| **Derived Parquet Versions (`analytical_parquet`)** | Retained while version exists; undone branches pruned when superseded | Keeps undo/redo fast without unbounded bloat |
| **SQL Query Result Cache (`query_export`)** | Auto-expire after `24 hours` (`PROPOSED`) | Avoids storing stale temporary query dumps |
| **Generated Reports (`report_export`)** | Retained while report record exists (or `90 days` `PENDING` policy) | Users can re-download past reports |
| **Password Reset / Recovery Tokens** | Managed internally by **Supabase Auth** (`CONFIRMED` provider) | Eliminates custom application reset-token storage |
| **Audit Events (`audit_events`)** | Retained per workspace lifetime (or `180–365 days` `PENDING`) | Security & troubleshooting visibility |

---

## 3. Deletion Behavior (`PROPOSED` — Requires Approval Before Production)

1. **Dataset Deletion:**
   - User confirms modal warning.
   - Database deletes `dataset`, `dataset_versions`, `dataset_columns`, `cleaning_operations`, `eda_results` (preserving or warning on dependent visualizations/dashboards).
   - Background cleanup job deletes associated `stored_files` blobs from Object Storage.
2. **Project Deletion:**
   - Cascades cleanly to datasets, saved queries, query runs, visualizations, dashboards, reports, and triggers async blob removal for all owned `stored_files`.
3. **Account Deletion (`CONFIRMED` 30-day recovery period / `PENDING` & `PROPOSED` cleanup & backup rules):**
   - **30-Day Recovery Period (`CONFIRMED`):** Mark `users.status = 'pending_deletion'`, record `deletion_requested_at` and `deletion_scheduled_for` (`+30 days`), immediately revoke active sessions, emit a security notification, and allow account recovery at any time during the 30-day window.
   - **Post-30-Day Purge & Retry Strategy (`PENDING` / `PROPOSED`):** Exact scheduled cleanup job, idempotent purge sequence across Object Storage (`workspaces/{workspace_id}/`), Supabase PostgreSQL metadata, and Supabase Auth (`auth.users`), and retry/dead-letter handling remain `PENDING` / `PROPOSED`.
   - **Backup Retention & Deletion Handling (`PENDING` / `PROPOSED`):** How permanently purged account data ages out of Supabase PostgreSQL automated backups/PITR and Object Storage versioning remains `PENDING` / `PROPOSED`.

---

## Related Documents

- [Database Design](./DATABASE_DESIGN.md)
- [Data Privacy](../05-security/DATA_PRIVACY.md)
- [Backup and Recovery](../08-infrastructure/BACKUP_AND_RECOVERY.md)
