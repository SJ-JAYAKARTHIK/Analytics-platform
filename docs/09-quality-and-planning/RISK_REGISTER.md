# Risk Register

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** Living Risk Log  

---

## Simple Explanation

Every software project faces predictable traps—like slow queries freezing the server, malicious files crashing uploads, or building extra features nobody asked for. The **Risk Register** lists these dangers upfront along with the exact safeguards we are designing to stop them.

---

## Active Risks & Mitigations

| ID | Risk | Likelihood | Impact | Mitigation Strategy |
|---|---|---|---|---|
| `RSK-01` | **DuckDB OOM / Blocking API:** Heavy concurrent SQL queries lock or crash FastAPI | High (if unmitigated) | Critical | Execute DuckDB in isolated ephemeral worker/subprocess contexts with `memory_limit`, `threads`, and `30s` timeout (`ADR-004`). |
| `RSK-02` | **Cross-User Data Leak (IDOR):** User accesses another user's project/dataset/file by guessing UUID | Medium | Critical | Mandatory `workspace_id` scoping in all repository queries, auth dependencies, and authenticated file streaming (`AUTHORIZATION_DESIGN.md`). |
| `RSK-03` | **Malicious File Upload / `.xlsx` ZIP Bomb:** Crafted upload exhausts disk/RAM or triggers XXE | Medium | High | Strict byte cap (`50 MB`), magic-byte checks, bounded ZIP decompression limit, randomized storage keys, disabled XML external entities (`DATA_INGESTION.md`). |
| `RSK-04` | **Scope Creep:** Adding pricing, team/RBAC, or premature V5–V7 features delays V1–V4 | High | High | Strict Scope Restrictions enforced in `PRODUCT_VISION.md` and `FEATURE_CATALOGUE.md`; all out-of-scope items blocked until explicit approval. |
| `RSK-05` | **Browser Freeze on Large Datasets:** Loading 100k+ rows into React DOM or Plotly crashes user tab | High (if unmitigated) | High | Server-side paginated previews (`<= 200` rows), server-side chart aggregations, scatter sampling cap (`<= 5,000` pts). |
| `RSK-06` | **Data Loss on Cleaning Mistakes:** User overwrites raw spreadsheet accidentally | Medium | High | Immutable `v1` original uploads + derived `v2+` Parquet snapshots + before/after preview + Undo/Redo (`DATA_VERSIONING.md`). |
| `RSK-07` | **Beginner Confusion with Stats / SQL Errors:** Technical jargon drives away students/non-coders | Medium | Medium | Plain-English UI labels, beginner SQL error translator, Automated EDA tooltips, and Learning Resources section. |
| `RSK-08` | **AI Prompt Injection / Hallucination (Version 5):** Malicious CSV text hijacks LLM or AI invents fake metrics | High (when V5 built) | High | Treat data as untrusted delimiters, AST read-only SQL allowlist, sandboxed Python, mandatory evidence display (`AI_SAFETY_AND_VALIDATION.md`). |
| `RSK-09` | **ML Data Leakage (Version 6):** Scaling/imputation before train/test split produces misleading accuracy | Medium | Medium | Enforce `train_test_split` prior to fitting Scikit-learn `Pipeline` + automated ID-column warnings (`MACHINE_LEARNING_ARCHITECTURE.md`). |
| `RSK-10` | **Unverified Backups:** Backup exists on paper but fails during real outage | Medium | Critical | Mandatory staging restore drill before production launch (`BACKUP_AND_RECOVERY.md`). |

---

## Related Documents

- [Architecture Decisions](../03-architecture/ARCHITECTURE_DECISIONS.md)
- [Security Requirements](../05-security/SECURITY_REQUIREMENTS.md)
- [Development Roadmap](./DEVELOPMENT_ROADMAP.md)
