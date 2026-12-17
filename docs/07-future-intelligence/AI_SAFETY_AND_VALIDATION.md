# AI Safety and Validation (Version 5 — Future)

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `DEFERRED` (Scheduled for **Version 5**)  

---

## Simple Explanation

Because an AI writes code and reads user spreadsheets, two serious dangers exist: (1) someone might hide sneaky instructions inside a CSV cell (*prompt injection*) to trick the AI, or (2) the AI might write unsafe SQL or Python code. **AI Safety & Validation** locks the AI inside strict guardrails so it can only read authorized data and run safe, read-only calculations.

---

## 1. Core AI Security Principles (`CONFIRMED`)

1. **AI Cannot Bypass Authorization:** Context retrieval and query execution run strictly under the authenticated user's `current_workspace.id`.
2. **Dataset Content is Untrusted Input:** Text inside CSV/Excel/JSON cells must be treated as raw data, never as system instructions.
3. **Read-Only SQL Validation:** AI-generated SQL passes through the exact same `sqlglot` AST allowlist (`SELECT` / `WITH` only), project table scope check, DuckDB `enable_external_access = false`, memory limit, and timeout as SQL Lab.
4. **Sandboxed Python Execution (`PROPOSED`):** Any AI-generated Python analysis must run inside an isolated container/microVM sandbox (no network access, no filesystem access outside read-only dataset path, strict CPU/RAM/time limits, and AST import allowlist limited to `pandas`, `numpy`, `scipy`, `statsmodels`).
5. **Minimum Data Exposure:** Prefer sending schema + summary statistics to external LLM APIs rather than raw spreadsheet rows; scrub/minimize sensitive column values where configured.

---

## 2. Prompt Injection & Output Validation Pipeline (`PROPOSED`)

```mermaid
flowchart LR
    C["Dataset Metadata (Untrusted Data Delimiters)"] --> P["Structured System Prompt"]
    Q["User Question"] --> P
    P --> LLM["AI Provider"]
    LLM --> V{"Validate Output Schema"}
    V -- Invalid --> REJ["Safe Error / Retry"]
    V -- SQL --> AST["sqlglot Read-Only AST & Table Check"]
    V -- Python --> PY["Isolated No-Network Sandbox"]
    AST --> RUN["Isolated DuckDB"]
    PY --> RUN2["Return Bounded Summary JSON"]
```

### Mandatory Pre-Execution Checks
- Reject any SQL statement touching unowned tables or containing non-read-only commands.
- Optionally let users inspect generated SQL and confirm execution (configurable "Inspect before running" mode `PROPOSED`).
- Cap max LLM calls per user/hour to prevent runaway API bills (`PENDING` budget rules).

---

## Related Documents

- [AI Analyst Architecture](./AI_ANALYST_ARCHITECTURE.md)
- [SQL Engine Design](../04-database-and-data/SQL_ENGINE_DESIGN.md)
- [Security Requirements](../05-security/SECURITY_REQUIREMENTS.md)
- [Data Privacy](../05-security/DATA_PRIVACY.md)
