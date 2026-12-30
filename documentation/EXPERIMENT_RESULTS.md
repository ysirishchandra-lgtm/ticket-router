# Faculty Lab Experiment Results

**Execution Date**: `2026-12-30` (`Google Colab Python 3.13.18 CPU`)  
**Pipeline**: `TfidfVectorizer(max_features=5000, ngram_range=(1, 2), sublinear_tf=True)` -> `LogisticRegression(C=1.0, max_iter=1000, random_state=42)`

---

## 1. Dataset Statistics

- **Raw Synthetic Dataset (`data/raw/tickets.csv`)**: `600` records (`85,004` bytes), `4` columns (`ticket_id`, `subject`, `description`, `queue`), `0` missing values, `600` unique `ticket_id` values.
- **Template Similarity**: `248` rows shared identical `(subject + description)` strings across random variations because all `600` records derive from `60` templates (`10` per queue) + `8` generic context sentences.
- **Stratified Split (`80/20`, `random_state=42`)**:
  - **Training Set**: `480` tickets (`80` per queue across all `6` support queues)
  - **Held-Out Test Set**: `120` tickets (`20` per queue across all `6` support queues)

---

## 2. Held-Out Test Evaluation (`120` Synthetic Tickets)

Recorded in [`../metrics/faculty_metrics.json`](../metrics/faculty_metrics.json) and verified via `dvc metrics show`:

| Metric | Value |
| :--- | :---: |
| **Accuracy** | `1.0000` (`120 / 120`) |
| **Precision (Weighted)** | `1.0000` |
| **Recall (Weighted)** | `1.0000` |
| **F1-Score (Weighted)** | `1.0000` |
| **Macro F1-Score** | `1.0000` |

### Per-Class Classification Report

| Support Queue | Precision | Recall | F1-Score | Support |
| :--- | :---: | :---: | :---: | :---: |
| `Billing and Payments` | `1.00` | `1.00` | `1.00` | `20` |
| `Customer Service` | `1.00` | `1.00` | `1.00` | `20` |
| `IT Support` | `1.00` | `1.00` | `1.00` | `20` |
| `Product Support` | `1.00` | `1.00` | `1.00` | `20` |
| `Returns and Exchanges` | `1.00` | `1.00` | `1.00` | `20` |
| `Technical Support` | `1.00` | `1.00` | `1.00` | `20` |

A visual `6 x 6` Confusion Matrix plot generated directly from `model.predict(test_df["text"])` is preserved inline inside Step 27 of [`../notebooks/Ticket_Router_Student_Executed.ipynb`](../notebooks/Ticket_Router_Student_Executed.ipynb).

---

## 3. Serialized Model Inference Verification (`Step 28`)

Reloaded `models/ticket_router_model.pkl` (`86,636` bytes, MD5 `9629fbc3413f4353a024158cc8bd0a04`):
1. `"My card payment failed and I was billed twice for my monthly invoice."` -> **`Billing and Payments`** (Confidence: `0.6498`)
2. `"Cannot connect to corporate VPN after resetting laptop password."` -> **`IT Support`** (Confidence: `0.6918`)

---

## 4. Synthetic-Data Interpretation Caveat

Achieving `1.0000` accuracy here demonstrates that the preprocessing, vectorization, Logistic Regression classifier, DVC lockfile, and MLflow logging work cleanly on synthetic data—it does **not** generalize to noisy real-world customer complaints (where the separate production `TicketRouter` project scores `55.86%` TF-IDF baseline and `55.25%` FastText accuracy across `4,257` real test tickets).
