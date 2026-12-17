# AI Data Analyst Architecture (Version 5 — Future)

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `DEFERRED` (Scheduled for **Version 5** — Not part of Versions 1–4 initial release)  

---

## Simple Explanation

In **Version 5**, users will be able to type plain-English questions like *"Why did sales drop in March?"* or *"Show me top 5 products by profit margin."* The **AI Data Analyst** translates the question into real DuckDB SQL or Python calculations, runs them safely on the server, and replies with an easy-to-read explanation **plus the exact SQL and numbers** that prove the answer.

> [!NOTE]
> **Strict Release Boundary:** AI Data Analyst is a **Version 5** feature (`DEFERRED`). Do not build mock AI chat screens or fake hardcoded AI insights during Versions 1–4.

---

## 1. Planned Capabilities (`Version 5`)

- Ask natural-language questions about an authorized dataset version.
- Generate inspectable **SQL** (DuckDB) and **Python** analysis snippets.
- Explain computed results in beginner-friendly language.
- Identify notable trends, correlations, and anomalies grounded in EDA/SQL outputs.
- Recommend Plotly visualizations (one-click "Open in Visualization Studio").
- **Show Evidence:** Expandable drawer showing exact dataset version, columns queried, SQL executed, row count, and distinction between **Computed Facts** vs. **AI Interpretation**.

---

## 2. Provider-Agnostic Architecture (`PROPOSED`)

```mermaid
flowchart TD
    U["User Question + Selected Dataset Version"] --> API["FastAPI AI Service"]
    API --> AUTH["Verify Workspace & Dataset Ownership"]
    AUTH --> CTX["Build Minimal Schema Context (Column Names, Types, Safe Summary Stats)"]
    CTX --> ADP["AI Provider Adapter Interface (Gemini / OpenAI / Anthropic / Local)"]
    ADP --> VAL["AI Safety & SQL/Python Validator"]
    VAL --> EXEC["Isolated DuckDB / Sandboxed Python Executor"]
    EXEC --> ANS["Grounded Explanation Generator (Facts + SQL + Chart Spec)"]
    ANS --> U
```

### Provider Adapter Pattern (`PROPOSED`)
- Define a clean internal interface (`AIProviderAdapter`) in `backend/app/domains/ai/` so the LLM provider can be swapped without rewriting analytics logic.
- All provider API keys (`AI_API_KEY`) stay strictly server-side (`CONFIRMED`).
- Specific LLM vendor, model tier, token budget, and zero-retention enterprise terms remain `PENDING` until Version 5 starts.

---

## 3. Grounding & Anti-Hallucination Rules (`CONFIRMED`)

1. **Never invent numbers:** The AI model never guesses sums, averages, or row counts from memory; it must propose a SQL/Python step executed by the real analytical engine.
2. **Transparent uncertainty:** If data lacks required columns or sample size is too small, the AI explicitly states what is missing rather than fabricating an answer.
3. **Separate Facts from Interpretation:** UI renders computed tables/SQL outputs separately from narrative commentary.

---

## Related Documents

- [AI Safety and Validation](./AI_SAFETY_AND_VALIDATION.md)
- [SQL Engine Design](../04-database-and-data/SQL_ENGINE_DESIGN.md)
- [Release Plan](../01-product/RELEASE_PLAN.md)
