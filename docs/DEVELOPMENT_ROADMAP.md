# Development Roadmap

**Project:** Analytics & AI Platform  
**Development environment:** Google Antigravity  
**Approach:** Build step by step, verify each milestone, then continue.

## 1. Working principles

- Build a modular monolith first; avoid premature microservices.
- Keep code understandable and organized.
- Ask the coding agent to make small, reviewable changes.
- Never accept large code changes without inspecting and testing them.
- Do not commit secrets, credentials, or real private datasets.
- Every feature must have loading, empty, success, and error states.
- Keep documentation updated as decisions change.
- Use Git commits at meaningful checkpoints.

## 2. Phases and deliverables

### Phase 0 — Project foundation
**Deliverables**
- Repository created and opened in Antigravity.
- Frontend and backend project skeletons.
- Environment variable examples and `.gitignore`.
- Formatting, linting, and basic tests.
- README with local setup instructions.

**Exit criteria**
- Frontend starts locally.
- Backend starts locally and exposes a health endpoint.
- No secrets are committed.

### Phase 1 — Design system and application shell
**Deliverables**
- Global colors, typography, spacing, and reusable UI tokens.
- Light theme using the agreed palette.
- Responsive application shell.
- Collapsible sidebar and top navigation.
- Overview dashboard with honest empty states and sample-only mock content clearly marked.

**Exit criteria**
- Navigation works.
- Layout is usable at desktop, tablet, and mobile widths.
- Shared components are reused rather than duplicated.

### Phase 2 — Authentication and workspaces
**Deliverables**
- Authentication approach selected and documented.
- Sign-up/sign-in/sign-out flows.
- Personal workspace creation.
- Workspace membership and initial roles.
- Server-side authorization checks.

**Exit criteria**
- Users cannot access another user's workspace resources by changing IDs or URLs.
- Session handling and error states are tested.

### Phase 3 — Projects and dataset uploads
**Deliverables**
- Create, rename, archive, and delete projects.
- CSV and Excel upload.
- File validation and storage.
- Dataset list and metadata.
- Upload processing status.

**Exit criteria**
- Uploads are stored safely.
- Original files are preserved.
- Invalid files produce clear errors.
- Dataset access is workspace-scoped.

### Phase 4 — Data preview, profiling, and cleaning
**Deliverables**
- Paginated/limited data preview.
- Schema and data-type inspection.
- Missing-value and duplicate profiling.
- Basic cleaning transformations.
- Dataset version/history model.

**Exit criteria**
- Original data is not overwritten.
- Transformations produce reproducible derived outputs.
- Large files do not freeze the web request or browser.

### Phase 5 — SQL Lab
**Deliverables**
- SQL editor and dataset explorer.
- Restricted query execution.
- Results table and execution status.
- Saved queries and history.

**Exit criteria**
- Read-only access is enforced.
- Query timeout and resource limits work.
- Users cannot query data outside their authorized workspace.

### Phase 6 — EDA and statistics
**Deliverables**
- Descriptive statistics.
- Distribution and correlation analysis.
- Basic statistical tests with assumptions explained.
- Chart generation.

**Exit criteria**
- Results are computed from the selected dataset/version.
- Sample size and missing-data handling are visible.

### Phase 7 — Visualization Studio and dashboards
**Deliverables**
- Chart configuration.
- Dashboard layout and persistence.
- Filters and refresh behavior.
- Dashboard access controls.

**Exit criteria**
- Saved dashboards reopen correctly.
- Charts use real query/dataset results.
- Shared dashboards respect permissions.

### Phase 8 — Reports and exports
**Deliverables**
- CSV and Excel export.
- PDF report generation.
- Report history and download permissions.

**Exit criteria**
- Exports match the selected data and filters.
- Sensitive data is not exposed through public file URLs.

### Phase 9 — AI Data Analyst
**Deliverables**
- AI provider adapter.
- Dataset-aware question answering.
- SQL generation and inspection.
- Restricted read-only query execution.
- Grounded answers with data context and limitations.

**Exit criteria**
- AI cannot bypass permissions.
- Generated SQL is validated and resource-limited.
- Answers distinguish calculated facts from interpretation.
- Provider secrets remain server-side.

### Phase 10 — Machine Learning Lab
**Deliverables**
- Regression, classification, and clustering workflows.
- Train/test split and baseline models.
- Appropriate evaluation metrics.
- Model metadata and artifact storage.

**Exit criteria**
- Prevent common data leakage mistakes.
- Show reproducibility details and model limitations.
- Training runs as background jobs when needed.

### Phase 11 — Pipelines and collaboration
**Deliverables**
- Repeatable processing workflows.
- Scheduling and monitoring.
- Team invitations and role management.
- Activity history and audit events.

**Exit criteria**
- Job retries and failures are visible.
- Permissions are tested for each role.
- Scheduled jobs are observable and recoverable.

### Phase 12 — Production readiness
**Deliverables**
- Dockerized deployment.
- CI/CD.
- Managed database and object storage.
- TLS, secrets management, backups, monitoring, and alerts.
- Security and performance testing.
- Recovery and rollback documentation.

**Exit criteria**
- Backup restoration is tested.
- Production configuration contains no committed secrets.
- Critical workflows pass end-to-end tests.
- Operational ownership and support procedures are documented.

## 3. First implementation session checklist

- [ ] Confirm Antigravity is installed and opens successfully.
- [ ] Confirm Node.js/npm and Git are installed.
- [ ] Create the `analytics-platform` repository folder.
- [ ] Initialize Git.
- [ ] Create the initial frontend with Next.js, TypeScript, and Tailwind CSS.
- [ ] Run the development server.
- [ ] Open the local website in a browser.
- [ ] Make the first small, verified commit.

## 4. Suggested Git checkpoints

Use descriptive commits such as:
- `chore: initialize repository`
- `feat: add application shell`
- `feat: add responsive navigation`
- `feat: add workspace overview`
- `test: add project access tests`

## 5. How to work with Antigravity

For each task:
1. State the specific outcome and acceptance criteria.
2. Ask the agent to inspect the existing project before editing.
3. Ask for a short plan and the files it intends to change.
4. Review the plan before allowing broad edits.
5. Make the smallest useful implementation.
6. Run the relevant commands and tests.
7. Inspect the result in the browser.
8. Fix issues before moving on.
9. Commit the working state.

Do not ask the agent to build the entire platform in one prompt. Keep changes small and understandable.

## 6. Definition of done

A feature is not complete just because its screen looks finished. It is complete when:
- The user can perform the intended action.
- Backend validation and authorization exist where required.
- Loading, empty, success, and failure states are handled.
- Tests cover important logic and access boundaries.
- The UI works at relevant screen sizes.
- Documentation is updated.
- No secrets or sensitive sample data are exposed.
