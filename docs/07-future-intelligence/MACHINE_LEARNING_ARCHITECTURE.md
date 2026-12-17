# Machine Learning Lab Architecture (Version 6 — Future)

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `DEFERRED` (Scheduled for **Version 6** — Uses **Scikit-learn**)  

---

## Simple Explanation

In **Version 6**, users can move beyond describing past data to making predictions—like predicting house prices (**Regression**), predicting whether a customer will churn (**Classification**), or grouping similar customers (**Clustering**). **Machine Learning Lab** guides beginners safely through choosing features, splitting train/test data properly, comparing baseline algorithms, and avoiding common statistical traps.

> [!NOTE]
> **Strict Release Boundary:** Machine Learning Lab is a **Version 6** module (`DEFERRED`). Do not implement ML endpoints or tables in Versions 1–4.

---

## 1. Planned Capabilities (`Version 6`)

- **Task Families (`CONFIRMED`):**
  1. **Regression:** Linear/Ridge/Random Forest/Gradient Boosting baseline models (`RMSE`, `MAE`, `R²`).
  2. **Classification:** Logistic Regression/Decision Tree/Random Forest/Gradient Boosting (`Accuracy`, `Precision`, `Recall`, `F1`, `ROC-AUC`, Confusion Matrix).
  3. **Clustering:** K-Means / Hierarchical / DBSCAN (`Silhouette Score`, cluster profiles).
- **Guided Setup:** Target column selector, feature selection, automatic preprocessing (imputation, scaling, one-hot encoding inside a Scikit-learn `Pipeline`), and **Train/Test Split** (with optional stratification for classification).
- **Algorithm Comparison:** Train multiple baseline algorithms on the exact same split and compare metrics side by side.
- **Explainability:** Feature importance / coefficient charts rendered with Plotly, plus plain-English model limitations.

---

## 2. Data Leakage Prevention (`CONFIRMED`)

A common beginner mistake is computing imputations or scalers on the *entire* dataset before splitting train and test sets (leaking test information into training). Our ML engine enforces:
- Split `train` and `test` **first** before fitting any imputer, encoder, or scaler (`sklearn.pipeline.Pipeline` + `ColumnTransformer` fit strictly on `X_train`).
- Warn users if an ID-like unique column (e.g., `customer_id`), constant column, or post-outcome column is selected as a feature, or if severe class imbalance exists.
- Record exact `dataset_version_id`, random seed, split ratio, preprocessing steps, and library version for full reproducibility.

---

## 3. Asynchronous Training & Artifact Storage (`PROPOSED`)

```mermaid
flowchart LR
    U["Configure ML Experiment"] --> API["POST /api/v1/ml/experiments"]
    API --> Q["Queue Training Job (analysis_jobs)"]
    Q --> W["Worker: Split -> Sklearn Pipeline -> Evaluate -> Feature Importance"]
    W --> OBJ["Save Serialized Model Artifact (joblib/skops) in Private Storage"]
    W --> PG["Persist ml_models Metadata & Metrics"]
```

- Training runs strictly inside background workers with memory/time limits.
- Prefer safer model serialization (`skops` or strictly private workspace-scoped `joblib` never loaded from untrusted external uploads).

---

## Related Documents

- [Release Plan](../01-product/RELEASE_PLAN.md)
- [Data Versioning](../04-database-and-data/DATA_VERSIONING.md)
- [System Architecture](../03-architecture/SYSTEM_ARCHITECTURE.md)
