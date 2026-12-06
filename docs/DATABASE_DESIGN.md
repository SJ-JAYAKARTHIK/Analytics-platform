# Database Design

**Project:** Analytics & AI Platform  
**Status:** Initial logical model — not yet a production migration

## 1. Design principles

- PostgreSQL is the source of truth for application metadata.
- Every tenant-owned record is associated with a workspace.
- A user may belong to more than one workspace.
- Projects organize datasets and analytical artifacts.
- Original uploaded files are preserved; derived data is tracked separately.
- Store file bytes in object storage and references/metadata in PostgreSQL.
- Use UUID primary keys, timestamps, foreign keys, indexes, and explicit deletion policies.
- Enforce authorization in backend services; consider PostgreSQL row-level security as an additional defense after the access model is finalized.

## 2. Core entities

| Entity | Purpose |
|---|---|
| `users` | Account identity and profile |
| `workspaces` | Individual or organization workspace |
| `workspace_memberships` | User membership and role |
| `projects` | Work organized by a user/team |
| `datasets` | Dataset metadata and processing state |
| `stored_files` | Object-storage references and file metadata |
| `dataset_versions` | Original and derived dataset versions |
| `analysis_jobs` | Upload, profiling, cleaning, and model job status |
| `saved_queries` | Saved SQL and query metadata |
| `query_runs` | Execution history and result metadata |
| `dashboards` | Dashboard metadata and layout definition |
| `reports` | Generated report metadata |
| `ml_models` | Model metadata and artifact reference |
| `activity_events` | Important user/workspace actions |

## 3. Relationship overview

```mermaid
erDiagram
    USERS ||--o{ WORKSPACE_MEMBERSHIPS : joins
    WORKSPACES ||--o{ WORKSPACE_MEMBERSHIPS : has
    WORKSPACES ||--o{ PROJECTS : contains
    PROJECTS ||--o{ DATASETS : contains
    DATASETS ||--o{ DATASET_VERSIONS : has
    DATASETS ||--o{ STORED_FILES : references
    PROJECTS ||--o{ ANALYSIS_JOBS : runs
    PROJECTS ||--o{ SAVED_QUERIES : contains
    SAVED_QUERIES ||--o{ QUERY_RUNS : produces
    PROJECTS ||--o{ DASHBOARDS : contains
    PROJECTS ||--o{ REPORTS : contains
    PROJECTS ||--o{ ML_MODELS : contains
    WORKSPACES ||--o{ ACTIVITY_EVENTS : records
```

## 4. Suggested table fields

These are starting fields. Exact SQL types, constraints, indexes, and deletion behavior should be finalized in migrations.

### `users`
- `id` UUID primary key
- `email` unique, normalized
- `display_name`
- `password_hash` only if self-managed password authentication is selected
- `status`
- `created_at`, `updated_at`

Do not store plaintext passwords. If an external identity provider is selected, store provider subject identifiers instead of a local password hash.

### `workspaces`
- `id` UUID primary key
- `name`
- `slug` unique according to chosen scope
- `workspace_type` (`personal`, `organization`)
- `created_by` references users
- `created_at`, `updated_at`

### `workspace_memberships`
- `id` UUID primary key
- `workspace_id` references workspaces
- `user_id` references users
- `role` (initial proposal: `owner`, `admin`, `editor`, `viewer`)
- `status`
- `joined_at`
- Unique constraint on (`workspace_id`, `user_id`)

### `projects`
- `id` UUID primary key
- `workspace_id` references workspaces
- `name`, `description`
- `created_by` references users
- `status` (`active`, `archived`)
- `created_at`, `updated_at`

### `datasets`
- `id` UUID primary key
- `workspace_id` references workspaces
- `project_id` references projects
- `name`, `original_filename`
- `format`
- `status` (`uploaded`, `queued`, `processing`, `ready`, `failed`)
- `row_count`, `column_count` nullable until profiled
- `schema_summary` JSONB
- `created_by` references users
- `created_at`, `updated_at`

### `stored_files`
- `id` UUID primary key
- `workspace_id` references workspaces
- `dataset_id` references datasets
- `storage_key` unique and non-guessable
- `file_role` (`original`, `derived`, `export`, `model_artifact`)
- `content_type`, `size_bytes`, `checksum`
- `created_at`

Never construct storage paths directly from untrusted filenames. Keep original filename as display metadata only.

### `dataset_versions`
- `id` UUID primary key
- `dataset_id` references datasets
- `version_number`
- `parent_version_id` nullable self-reference
- `stored_file_id` references stored_files
- `operation_summary` JSONB
- `created_by` references users
- `created_at`
- Unique constraint on (`dataset_id`, `version_number`)

### `analysis_jobs`
- `id` UUID primary key
- `workspace_id` references workspaces
- `project_id` references projects
- `dataset_id` nullable reference
- `job_type`
- `status` (`queued`, `running`, `succeeded`, `failed`, `cancelled`)
- `progress` bounded numeric/percentage
- `parameters` JSONB, validated and free of secrets
- `result_summary` JSONB
- `error_code`, safe `error_message`
- `created_by` references users
- `started_at`, `finished_at`, `created_at`

### `saved_queries`
- `id` UUID primary key
- `workspace_id` references workspaces
- `project_id` references projects
- `name`, `sql_text`
- `created_by` references users
- `created_at`, `updated_at`

### `query_runs`
- `id` UUID primary key
- `saved_query_id` nullable reference
- `workspace_id` references workspaces
- `project_id` references projects
- `executed_by` references users
- `status`, `duration_ms`, `row_count`
- `result_reference` nullable
- `safe_error_summary`
- `created_at`

Avoid storing unlimited query result rows in ordinary relational tables. Store bounded results or references to controlled temporary result storage.

### `dashboards`
- `id` UUID primary key
- `workspace_id` references workspaces
- `project_id` references projects
- `name`, `description`
- `layout_definition` JSONB with validated schema
- `created_by` references users
- `created_at`, `updated_at`

### `reports`
- `id` UUID primary key
- `workspace_id` references workspaces
- `project_id` references projects
- `name`, `format`, `status`
- `stored_file_id` nullable reference
- `created_by` references users
- `created_at`, `completed_at`

### `ml_models`
- `id` UUID primary key
- `workspace_id` references workspaces
- `project_id` references projects
- `dataset_version_id` references dataset_versions
- `name`, `task_type`, `algorithm`
- `parameters` JSONB
- `metrics` JSONB
- `artifact_file_id` nullable reference
- `status`, `created_by`, `created_at`

### `activity_events`
- `id` UUID primary key
- `workspace_id` references workspaces
- `actor_user_id` nullable reference
- `event_type`
- `resource_type`, `resource_id`
- `metadata` JSONB with sensitive values excluded
- `created_at`

## 5. Important constraints and indexes

- Index foreign keys used in joins and access checks.
- Index workspace and project IDs on tenant-owned records.
- Enforce uniqueness for workspace membership and dataset version numbers.
- Validate enum/status values and progress ranges.
- Use database constraints for invariants where practical.
- Use transactions when creating related records.
- Avoid cascading deletion of original files or important records without an explicit retention policy.
- Define soft-delete versus hard-delete behavior before implementing user-facing deletion.

## 6. Tenant isolation rules

Every request for a workspace-owned resource must:
1. Authenticate the user.
2. Resolve the workspace.
3. Verify active membership and required role.
4. Verify that the requested project/dataset belongs to that workspace.
5. Perform the operation within that authorized scope.

Never rely on a UUID being difficult to guess as an access-control mechanism.

## 7. Data retention and privacy questions

Before production, decide:
- How long original uploads and derived files are retained.
- What happens to files when a project or workspace is deleted.
- Whether users can permanently delete accounts and data.
- How backups expire and how deletion requests interact with backups.
- Whether AI requests may include dataset samples, and what provider retention terms apply.
- Whether audit events have a separate retention period.

## 8. Implementation order

1. Users and workspaces.
2. Memberships and roles.
3. Projects.
4. Datasets and stored-file metadata.
5. Dataset versions and analysis jobs.
6. Saved queries and query runs.
7. Dashboards and reports.
8. ML model metadata and activity events.

Create versioned database migrations; do not rely on manually editing a production database.
