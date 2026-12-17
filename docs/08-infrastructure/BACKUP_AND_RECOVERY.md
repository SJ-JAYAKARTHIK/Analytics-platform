# Backup and Recovery

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Backup & Restore Testing Requirement) / `PROPOSED` (RPO/RTO Targets)  

---

## Simple Explanation

Hardware fails, accidental deletions happen, and software updates can go wrong. **Backup and recovery** ensures we save regular copies of our PostgreSQL database and uploaded files—and *actually practice restoring them* before launch so we know our safety net works.

---

## 1. Recovery Objectives (`PROPOSED` — Confirm Before Production)

| Metric | Target (`PROPOSED`) | Meaning |
|---|---|---|
| **RPO (Recovery Point Objective)** | `<= 24 hours` (hourly WAL/PITR `<= 15 min` when managed DB enabled) | Maximum acceptable window of data loss in a disaster |
| **RTO (Recovery Time Objective)** | `<= 2 hours` | Target time to restore service from scratch |

---

## 2. What Gets Backed Up & How (`PROPOSED`)

1. **Supabase PostgreSQL (Auth + Application Metadata):**
   - Automated daily logical/snapshot backups and Point-in-Time Recovery (PITR) WAL archiving in managed **Supabase PostgreSQL** (`CONFIRMED` provider).
   - Backups encrypted at rest and stored securely per platform resilience requirements.
   - **Backup Retention & Deletion Handling (`PENDING` / `PROPOSED`):** Exact backup/PITR retention duration and how permanently purged accounts (after the `CONFIRMED` **30-day recovery period**) age out of backups remain `PENDING` / `PROPOSED`.
2. **Object Storage (Uploaded Originals, Parquet Versions, Reports):**
   - Enable **Object Versioning** and cross-zone durability on the S3-compatible bucket.
   - Protect against accidental mass deletion via lifecycle/soft-delete rules.
3. **Infrastructure & Code:**
   - All application code, Dockerfiles, and Alembic migrations live in Git; secrets live in the cloud secrets manager (documented recovery procedure, never committed to Git).

---

## 3. Mandatory Restore Verification (`CONFIRMED`)

A backup that has never been restored is not a verified backup:
- Before production launch (and quarterly thereafter `PROPOSED`), perform a **staging restore drill**:
  1. Provision clean staging PostgreSQL instance.
  2. Restore latest backup snapshot.
  3. Verify `alembic current` and row counts across `users`, `projects`, `datasets`, `dataset_versions`.
  4. Verify sample restored `dataset_version` resolves cleanly to its Object Storage file.

---

## Related Documents

- [Data Lifecycle](../04-database-and-data/DATA_LIFECYCLE.md)
- [Deployment Architecture](./DEPLOYMENT_ARCHITECTURE.md)
- [Risk Register](../09-quality-and-planning/RISK_REGISTER.md)
