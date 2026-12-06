# System Architecture

**Project:** Analytics & AI Platform  
**Status:** Foundation draft

## 1. Architecture goals

- Start as a modular monolith with clearly separated modules.
- Keep the frontend, API, data processing, and storage responsibilities distinct.
- Support asynchronous work for large uploads, profiling, queries, and model training.
- Enforce workspace authorization at every data access boundary.
- Keep infrastructure replaceable; avoid premature microservices.

## 2. Proposed high-level architecture

```mermaid
flowchart TD
    U[Browser / User] --> FE[Next.js + React + TypeScript]
    FE --> API[FastAPI application]
    API --> AUTH[Authentication and authorization]
    API --> PG[(PostgreSQL)]
    API --> OBJ[(Object storage)]
    API --> Q[Background job queue]
    Q --> W[Worker processes]
    W --> ENG[DuckDB / Pandas / NumPy]
    W --> ML[Scikit-learn]
    W --> OBJ
    W --> PG
    API --> AI[AI provider adapter]
    AI --> API
```

This is a logical diagram. The initial deployment can run the API and worker in a small number of containers while preserving module boundaries.

## 3. Technology decisions

| Layer | Proposed technology | Responsibility |
|---|---|---|
| Frontend | Next.js, React, TypeScript | Pages, navigation, user interaction |
| Styling | Tailwind CSS | Consistent responsive UI |
| Backend API | Python, FastAPI | Business rules, authorization, API |
| Application database | PostgreSQL | Users, workspaces, projects, metadata |
| Analytics engine | DuckDB | Analytical SQL over supported data |
| Data processing | Pandas, NumPy | Profiling and transformations |
| Visualization | Plotly | Interactive charts |
| Machine learning | Scikit-learn | Initial ML workflows |
| Object storage | S3-compatible storage | Original and processed files |
| Background jobs | Redis + Celery (later milestone) | Long-running tasks |
| Packaging | Docker | Reproducible environments |

The job queue is a planned component. It should be introduced when asynchronous workloads are implemented, not added without a real use case.

## 4. Application boundaries

### Frontend
- Public marketing pages.
- Authentication screens.
- Authenticated workspace shell.
- Feature-specific screens.
- Shared design system and reusable components.
- Calls the backend through typed API clients.
- Never contains database credentials or provider secrets.

### Backend
Organize FastAPI code by domain:
- `auth`
- `users`
- `workspaces`
- `projects`
- `datasets`
- `data_quality`
- `cleaning`
- `queries`
- `analytics`
- `dashboards`
- `reports`
- `ai`
- `ml`
- `jobs`
- `audit`

Each domain should keep routes/controllers, schemas, services, and persistence concerns organized. Avoid a single giant route file.

### Data and file processing
- Original uploads are immutable.
- Store file bytes in object storage, not as large blobs in ordinary metadata tables.
- Store file metadata, ownership, checksums, schema summaries, and processing status in PostgreSQL.
- Use DuckDB/Pandas in controlled worker processes for analytical tasks.
- Use preview limits and pagination rather than loading entire datasets into the browser.
- Record transformations and create derived outputs without overwriting originals.

### AI integration
- Place AI access behind a provider adapter so providers can be changed.
- Pass only the minimum authorized context needed for a request.
- Treat dataset content as untrusted input, not instructions.
- Require permission checks before retrieval or execution.
- Validate generated SQL and execute with read-only credentials, allowlisted data sources, timeouts, and resource limits.
- Display generated SQL and explain the basis of answers.
- Do not send secrets or unrestricted database credentials to a model.

## 5. Data flow: upload to analysis

1. User selects a file in the frontend.
2. API authenticates the user and verifies workspace/project access.
3. API validates file metadata and upload policy.
4. File is stored in object storage under a non-guessable key.
5. PostgreSQL records the dataset and file metadata with an initial status.
6. A background job is queued for inspection and profiling.
7. Worker validates file contents, identifies schema, and calculates safe summary statistics.
8. Worker writes profiling results and updates job/dataset status.
9. Frontend polls or receives status updates and renders the preview.
10. Later cleaning and analysis jobs create derived outputs while preserving the original.

## 6. Security architecture

- Enforce authorization server-side on every project, dataset, query, and file request.
- Scope database records by workspace and verify membership before returning them.
- Use secure, httpOnly, sameSite cookies or a carefully designed token strategy; choose and document one before auth implementation.
- Hash passwords with a modern password-hashing algorithm if self-managed authentication is chosen.
- Store secrets in environment configuration or a secrets manager, never in source control.
- Validate file extension, MIME type, content signature, size, and parser behavior.
- Use randomized storage keys; do not trust user-supplied paths or filenames.
- Prevent path traversal and archive/decompression bombs.
- Use read-only, restricted SQL execution for user/AI analytical queries.
- Apply statement timeouts, memory/CPU limits, row limits, and concurrency limits.
- Add audit events for sensitive actions.
- Define retention, deletion, backup, and incident-response policies before production launch.

## 7. Reliability and performance

- Expensive operations run as jobs, not inside normal HTTP request handlers.
- Jobs have states such as queued, running, succeeded, failed, and cancelled.
- Use idempotency or deduplication for retryable jobs.
- Set upload, query, and worker resource limits.
- Paginate large result sets and cap previews.
- Add structured logs and request/job correlation IDs.
- Monitor API errors, job duration, queue depth, and storage usage.
- Back up PostgreSQL and test restoration; object storage needs its own retention/versioning strategy.

## 8. Deployment evolution

### Development
- Local frontend and API processes.
- Local PostgreSQL.
- Local file storage or a development S3-compatible service.
- Optional worker process when jobs are introduced.

### Staging
- Dockerized services.
- Separate staging database and storage.
- Test migrations and realistic access controls.
- No production secrets or real customer data unless explicitly approved.

### Production
- Managed PostgreSQL and object storage where practical.
- TLS, secret management, backups, monitoring, and alerting.
- Separate worker capacity from API capacity.
- CI/CD with tests and migration checks.
- Documented rollback and recovery process.

## 9. Suggested repository structure

```text
analytics-platform/
├── frontend/
│   ├── app/
│   ├── components/
│   ├── features/
│   ├── lib/
│   ├── styles/
│   └── public/
├── backend/
│   └── app/
│       ├── api/
│       ├── core/
│       ├── domains/
│       ├── workers/
│       └── main.py
├── database/
│   ├── migrations/
│   └── seeds/
├── docs/
├── infra/
├── tests/
├── .gitignore
└── README.md
```

This is a target structure, not a requirement to create every folder immediately. Add folders when their responsibilities are implemented.

## 10. Architecture decisions to revisit

- Authentication approach and identity provider.
- Object storage provider and region.
- Job queue technology and deployment topology.
- Data size and concurrency targets.
- AI provider, privacy requirements, and budget.
- Whether row-level database security is needed in addition to application authorization.
- Tenant isolation model and enterprise requirements.
