# Product Requirements Document (PRD)

**Project:** Analytics & AI Platform  
**Working name:** Not selected yet  
**Document status:** Foundation draft — decisions to validate during implementation

## 1. Product vision

Build a unified, approachable, and extensible platform that helps individuals and organizations move from raw data to useful insights and decisions.

**Core workflow:** Upload → Understand → Prepare → Analyze → Visualize → Predict → Decide.

The platform should be easy for students and first-time users while providing efficient, capable workflows for analysts, data scientists, business users, and teams.

## 2. Target users

- Students and learners exploring data analytics, SQL, statistics, and machine learning.
- Data analysts and business analysts working with datasets and dashboards.
- Data scientists and ML practitioners exploring data and training models.
- Business owners and managers seeking understandable insights.
- Teams and organizations that need shared workspaces and governed access.

We will build one product with progressive complexity rather than separate student and professional applications.

## 3. Product principles

1. **Useful functionality over decoration:** controls must perform real actions.
2. **Beginner-friendly by default:** explain unfamiliar concepts and provide guided paths.
3. **Advanced capability when needed:** expose advanced settings without overwhelming new users.
4. **Trustworthy results:** show data context, processing status, assumptions, and errors.
5. **Privacy and isolation:** users must only access workspaces and data they are authorized to use.
6. **Scalable foundations:** support asynchronous processing and replaceable infrastructure components.
7. **Accessible and responsive:** keyboard support, readable contrast, and layouts for desktop, tablet, and mobile.
8. **Traceable changes:** preserve original uploads and track transformations where appropriate.

## 4. Product modules

### 4.1 Overview dashboard
- Workspace summary, recent projects, recent activity, and quick actions.
- Clear states for new users with no projects or datasets.
- Avoid presenting fabricated metrics; all displayed values must come from real application data.

### 4.2 Project management
- Create, view, rename, archive, and delete projects.
- Organize datasets, analyses, queries, dashboards, and reports by project.
- Show project ownership and access.

### 4.3 Data sources and uploads
Initial formats:
- CSV
- Excel (`.xlsx`; support for legacy `.xls` can be evaluated)

Later integrations:
- JSON and Parquet files.
- Relational databases and cloud storage sources.

Requirements:
- Validate file type, size, and content.
- Show upload and processing progress.
- Store file metadata separately from file contents.
- Preserve the original upload.
- Provide clear errors for unsupported or malformed files.

### 4.4 Data profiling and cleaning
- Preview rows and columns.
- Detect data types, missing values, duplicates, and basic quality issues.
- Provide safe transformations such as rename, cast, filter, deduplicate, and missing-value handling.
- Preview changes before applying them.
- Preserve transformation history and make operations reproducible where feasible.

### 4.5 SQL Lab
- SQL editor with syntax highlighting.
- Dataset/table explorer.
- Execute queries against authorized project data.
- Display results, execution status, duration, and useful errors.
- Save queries and view query history.
- Apply read-only permissions, query timeouts, and resource limits to user/AI query execution.

### 4.6 Exploratory data analysis and statistics
- Descriptive statistics and distributions.
- Correlations and relationships.
- Appropriate statistical tests with explanations of assumptions and limitations.
- Generate charts from selected columns.
- Make sample size and missing-data handling visible.

### 4.7 Visualization Studio and dashboards
- Create charts from datasets and query results.
- Configure axes, labels, aggregation, filters, and chart types.
- Arrange charts into dashboards.
- Save, reopen, and share dashboards subject to permissions.
- Ensure charts remain understandable and accessible.

### 4.8 AI Data Analyst
- Ask natural-language questions about an authorized dataset.
- Generate explanations, suggested analyses, SQL, and visualizations.
- Show which dataset/columns and filters informed an answer.
- Allow users to inspect generated SQL before execution.
- Execute generated queries only in a restricted, read-only environment.
- Clearly distinguish computed results from model-generated interpretation.
- Do not claim certainty when data is insufficient.

### 4.9 Machine Learning Lab
- Initial model families: regression, classification, and clustering.
- Guide users through target/feature selection and train/test splitting.
- Provide baseline models and evaluation metrics appropriate to the task.
- Show data leakage warnings and limitations.
- Store model metadata and evaluation results.
- Advanced model deployment and registry features can follow later.

### 4.10 Data pipelines
- Define repeatable data preparation and processing workflows.
- Schedule and monitor jobs.
- Show run history, logs, failures, and retry status.
- Introduce orchestration only after core workflows are stable.

### 4.11 Reports and exports
- Export permitted data and results to CSV and Excel.
- Generate PDF reports in a later milestone.
- Include report title, date, data context, and relevant methodology.
- Respect workspace access controls.

### 4.12 Workspace and administration
- Individual workspaces initially, with a data model that supports organizations and teams.
- Membership and roles.
- Integrations and credential management.
- Account and workspace settings.
- Audit events for important actions.
- Billing can be added after product and usage requirements are understood.

## 5. First usable release (MVP)

The first usable release should support a complete, real workflow:

1. Create an account and private workspace.
2. Create a project.
3. Upload a CSV or Excel file.
4. Preview the dataset.
5. Profile data quality.
6. Perform basic cleaning operations.
7. Query the dataset with SQL.
8. Run basic EDA and create charts.
9. Save a dashboard.
10. Export a result.

AI, advanced ML, scheduling, and enterprise collaboration are later milestones. The MVP must not simulate these features as if they were operational.

## 6. UX and visual design decisions

- Light-first interface; dark mode may be added later.
- Primary blue: `#315CEB`.
- Secondary/AI indigo: `#7057D9`.
- Main background: `#F7F9FC`.
- Surface: `#FFFFFF`.
- Main text: `#172033`; secondary text: `#64748B`.
- Success: `#16865B`; warning: `#D97706`; danger: `#D14343`.
- Font: Inter; code font: JetBrains Mono.
- Icon family: Lucide.
- Fixed, collapsible desktop sidebar; slide-out navigation on smaller screens.
- Group navigation into Workspace, Data Preparation, Analytics, Intelligence, and Administration.
- Use clean cards, restrained borders/shadows, readable tables, and clear status messages.
- The public marketing website and authenticated application are separate experiences with a shared design system.

## 7. Navigation proposal

- **Workspace:** Overview, Projects, Datasets
- **Data Preparation:** Data Cleaning, SQL Lab
- **Analytics:** Explore Data (EDA), Visualization Studio, Dashboards, Reports
- **Intelligence:** AI Data Analyst, Machine Learning Lab, Data Pipelines
- **Administration:** Team & Members, Integrations, Settings

Use a prominent “New Project” action and an easily discoverable upload action.

## 8. Non-functional requirements

- Security: authentication, authorization, workspace isolation, secure secrets, safe file handling, and auditability.
- Reliability: clear job states, retries for appropriate background tasks, backups, and recovery procedures.
- Performance: pagination/preview limits, asynchronous processing for expensive operations, and query timeouts.
- Maintainability: modular code, typed API contracts, tests, migrations, and documentation.
- Accessibility: semantic controls, keyboard navigation, focus indicators, sufficient contrast, and non-color status cues.
- Observability: structured logs, error reporting, and job metrics without exposing sensitive data.

## 9. Success measures

Measure real product usage rather than vanity metrics:
- Percentage of users who successfully create a project and upload a dataset.
- Time from upload to first useful preview or insight.
- Completion rate of the upload-to-dashboard workflow.
- Query success rate and processing failure rate.
- User return and project reuse.
- User feedback on clarity, trust, and ease of use.

## 10. Open decisions

These require explicit decisions before the relevant implementation:
- Hosting provider and deployment region.
- Maximum upload sizes and supported dataset scale.
- Authentication provider versus self-managed authentication.
- AI model/provider, data retention, and cost controls.
- Pricing and usage limits.
- Organization invitation and role model details.
- Exact backup, retention, and deletion policies.
