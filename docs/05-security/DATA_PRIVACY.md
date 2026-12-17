# Data Privacy & Handling

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Privacy Principles) / `PENDING` (Legal Compliance & AI Terms)  

---

## Simple Explanation

Users may upload spreadsheets containing personal information like customer emails, salaries, or student grades. **Data privacy** means treating all uploaded datasets as confidential—never logging spreadsheet rows into server log files, never sharing data across accounts, never committing real user datasets to Git, and allowing users to delete their data cleanly.

---

## 1. Uploaded Dataset Confidentiality (`CONFIRMED`)

- **Private by Default:** All projects, datasets, queries, charts, dashboards, and reports are private to the owning user's personal workspace.
- **No Unapproved Public Links:** Initial versions (`V1–V4`) do not expose anonymous public dashboard or file URLs.
- **No Real Private Datasets in Repo:** `.gitignore` blocks `.csv`, `.xlsx`, `.parquet`, `.duckdb`, `uploads/`, and `storage/`. Test suites must use synthetic generated data only.

---

## 2. Logging & Error Redaction Rules (`CONFIRMED`)

Server logs and error responses must **never** record:
- Passwords, password hashes, Supabase access/refresh tokens, session cookies, or recovery tokens.
- Raw row contents from uploaded datasets (e.g., do not log entire failed CSV lines in production logs unless explicitly sanitized to column/row index).
- Full SQL query results.
- Secret environment variables (`SUPABASE_SERVICE_ROLE_KEY`, Supabase JWT secrets, `DATABASE_URL`, `S3_SECRET_ACCESS_KEY`, `AI_API_KEY`).

Instead, log safe metadata: `request_id`, `workspace_id`, `dataset_id`, `job_id`, `row_index`, `error_code`, and `duration_ms`.

---

## 3. Future AI Privacy Considerations (`DEFERRED` to Version 5)

Before enabling the Version 5 AI Data Analyst:
- Send **minimum required metadata** (column names, types, aggregate statistics) rather than raw dataset rows whenever possible.
- Clearly inform users if sample rows are sent to an external LLM API and select a provider/plan with **zero training on customer data** (`PENDING` provider selection).
- Treat all dataset cell text as untrusted data, not prompts (see [AI Safety and Validation](../07-future-intelligence/AI_SAFETY_AND_VALIDATION.md)).

---

## 4. User Data Deletion & Export Rights (`CONFIRMED` 30-Day Recovery / `PENDING` Legal & Purge Details)

- Users can export their datasets, query results, and reports cleanly.
- Account deletion includes a **`CONFIRMED` 30-day recovery period** before permanent purge of Supabase Auth identity, Supabase PostgreSQL metadata, and Object Storage blobs (see [Data Lifecycle](../04-database-and-data/DATA_LIFECYCLE.md)). Exact deletion cleanup/retry strategy and backup retention/deletion handling remain `PENDING` / `PROPOSED`.
- Formal Terms of Service, Privacy Policy, and regional compliance (e.g., GDPR deletion SLA) are `PENDING` before public launch.

---

## Related Documents

- [Data Lifecycle](../04-database-and-data/DATA_LIFECYCLE.md)
- [Security Requirements](./SECURITY_REQUIREMENTS.md)
- [Monitoring and Logging](../08-infrastructure/MONITORING_AND_LOGGING.md)
- [AI Safety and Validation](../07-future-intelligence/AI_SAFETY_AND_VALIDATION.md)
