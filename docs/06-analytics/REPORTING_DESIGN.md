# Reporting & Export Design

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (PDF, Excel, CSV Exports in Version 4) / `PROPOSED` (Rendering Pipeline)  

---

## Simple Explanation

After analyzing data and building charts, users often need to share their findings with teachers, managers, or clients as a clean file. The **Reporting Engine** packages dataset metadata, key statistics, findings, and charts into polished **PDF reports**, **Excel workbooks**, or **CSV files**—keeping every download protected behind user login checks.

---

## 1. Confirmed Export Formats (`Version 4`)

| Format | Primary Contents | Generator Stack (`PROPOSED`) |
|---|---|---|
| **PDF (`.pdf`)** | Executive summary, dataset version & sample size metadata, key EDA tables, rendered high-DPI chart images, findings notes | HTML/CSS template rendered via **WeasyPrint** (or Playwright PDF) + Plotly **Kaleido** static PNGs |
| **Excel (`.xlsx`)** | Multi-sheet workbook: `Summary` (KPIs & metadata), `Statistics` (EDA metrics), `Data` (filtered rows up to safe sheet cap) | `openpyxl` |
| **CSV (`.csv`)** | Clean UTF-8 CSV of dataset version, query result, or filtered table | `pyarrow.csv` / Python streaming `csv` |

---

## 2. Report Structure & Trustworthiness (`CONFIRMED`)

Every generated PDF or Excel report automatically includes a **Context & Methodology Header**:
- Report Title & Generation Timestamp (UTC / user format).
- Project Name, Dataset Name, and **exact Version (`v2`)**.
- Total rows analyzed and any active filters applied.
- Missing-data handling disclosures (matching EDA rules).

---

## 3. Asynchronous Generation & Secure Downloads (`PROPOSED`)

```mermaid
sequenceDiagram
    participant U as User
    participant API as FastAPI
    participant W as Report Worker
    participant OBJ as Object Storage

    U->>API: POST /api/v1/projects/{id}/reports (format=pdf)
    API->>API: Verify ownership, create reports row (queued)
    API-->>U: 202 Accepted (report_id, job_id)
    W->>W: Fetch stats, render chart PNGs via Kaleido, build PDF/XLSX
    W->>OBJ: Save artifact under private storage key
    W->>API: Update reports status=ready + stored_file_id
    U->>API: GET /api/v1/reports/{id}/download
    API->>API: Verify workspace ownership
    API-->>U: Stream file (Content-Disposition: attachment)
```

### Security Rules
- **No public unauthenticated S3 URLs (`CONFIRMED`):** Downloads go through authenticated `/reports/{id}/download` (or 60-second signed private S3 URLs after auth check).
- **CSV / Excel Formula Neutralization (`PROPOSED`):** Aligned with [Data Ingestion](../04-database-and-data/DATA_INGESTION.md#csv--excel-formula-injection-protection-on-export-proposed), neutralize dangerous leading formula characters (`=`, `+`, `-`, `@`, `\t`, `\r`) when exporting text cells to **CSV** and **Excel (`.xlsx`)**—**including cells where leading whitespace or control characters precede a formula trigger** (e.g., `" =CMD..."`, `"\t+1..."`)—by safely escaping/prefixing exported text (such as a leading `'`). Keep legitimate negative numeric values (e.g., `-42.50` in numeric columns) as real numeric values so they are not corrupted or falsely neutralized, and never modify the preserved original uploaded file.

---

## Related Documents

- [EDA Engine](./EDA_ENGINE.md)
- [Dashboard Design](./DASHBOARD_DESIGN.md)
- [Data Privacy](../05-security/DATA_PRIVACY.md)
- [Database Design](../04-database-and-data/DATABASE_DESIGN.md)
