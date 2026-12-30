# TicketRouter — Faculty MLOps Lab

**Reproducible Customer Support Ticket Classification using DVC, MLflow, TF-IDF and Logistic Regression.**

---

## 1. Project Overview

This repository contains the completed, independently executed **TicketRouter Faculty MLOps Lab** based on the faculty-supplied Colab notebook (`Ticket_Router.ipynb`). It demonstrates end-to-end data versioning, YAML-driven machine learning pipelines, experiment tracking, and scikit-learn model serialization in an isolated Google Colab environment (`/content/ticketrouter_faculty_lab`).

> **Scope Distinction**: This repository is dedicated strictly to the faculty MLOps lab reproduction (`600` synthetic tickets, `TF-IDF + LogisticRegression`). It is completely separate from the full production [TicketRouter](https://github.com/ysirishchandra-lgtm/TicketRouter) system (which uses `21,283` real tickets, PyTorch FastText, FastAPI, React, Docker, Render cloud deployment, and Evidently drift monitoring).

---

## 2. Key Technologies

| Component | Tool / Version Used in Colab | Role in This Lab |
| :--- | :--- | :--- |
| **Execution Environment** | Google Colab (`Python 3.13.18`, Linux CPU) | Interactive cloud execution & Google Drive persistence |
| **ML Pipeline & Classifier** | `scikit-learn 1.6.1`, `pandas 2.2.3` | Stratified splitting, `TfidfVectorizer`, `LogisticRegression` |
| **Configuration & Serialization** | `PyYAML 6.0.5`, `joblib 1.6.0` | Externalized `params.yaml` & `ticket_router_model.pkl` export |
| **Data & Pipeline Versioning** | `DVC 3.68.0` | Data pointers (`.dvc`), `dvc.yaml`, `dvc.lock`, Drive remote & cache |
| **Experiment Tracking** | `MLflow 3.19.0` | Isolated SQLite tracking (`runs`, params, metrics, model artifacts) |
| **Source Control** | Git (`main` branch) | Tracks source scripts, configs, `.dvc` pointers, and lockfiles |

---

## 3. ML Pipeline Architecture

```mermaid
flowchart LR
    RAW["data/raw/tickets.csv (DVC tracked)"] --> PREP["preprocess stage (src/preprocess.py)"]
    P1["params.yaml (preprocess)"] --> PREP
    PREP --> SPLITS["data/processed/train.csv & test.csv"]
    SPLITS --> TRAIN["train stage (src/train.py)"]
    P2["params.yaml (train)"] --> TRAIN
    TRAIN --> PKL["models/ticket_router_model.pkl (DVC tracked)"]
    TRAIN --> MET["metrics/faculty_metrics.json"]
    TRAIN --> MLF["Isolated MLflow SQLite & Artifacts"]
```

---

## 4. Synthetic Dataset Summary

Generated deterministically with `random.seed(42)` across six customer support categories (`60` templates x `10` variations + `8` context sentences):

| Property | Value |
| :--- | :--- |
| **Total Records** | `600` (`data/raw/tickets.csv`, `85,004` bytes, DVC MD5 `4a82d2f1640152c8b40dfb876053e7d8`) |
| **Training Split (80%)** | `480` records (`80` per support queue) |
| **Testing Split (20%)** | `120` records (`20` per support queue, stratified by `queue`) |
| **Missing Values / Unique IDs** | `0` nulls, `600` unique `ticket_id` values |
| **Support Queues (6)** | `Technical Support`, `Product Support`, `Customer Service`, `IT Support`, `Billing and Payments`, `Returns and Exchanges` |

---

## 5. Experiment Results

Verified output from [`metrics/faculty_metrics.json`](metrics/faculty_metrics.json) and `classification_report` on the `120`-ticket held-out synthetic split:

| Metric | Result | Notes |
| :--- | :---: | :--- |
| **Accuracy** | `1.0000` | `120 / 120` test tickets classified correctly |
| **Precision (Weighted)** | `1.0000` | Per-class `1.00` across all `6` queues (`20` support each) |
| **Recall (Weighted)** | `1.0000` | Zero false negatives across all `6` synthetic queues |
| **F1-Score (Weighted)** | `1.0000` | Evaluated via parameterized `src/train.py` |
| **Macro F1-Score** | `1.0000` | Equal-weighted average across all `6` classes |

**Live Inference Check (`ticket_router_model.pkl`, `86,636` bytes)**:
- *"My card payment failed and I was billed twice for my monthly invoice."* -> `Billing and Payments` (`0.6498` confidence)
- *"Cannot connect to corporate VPN after resetting laptop password."* -> `IT Support` (`0.6918` confidence)

> **Synthetic-Data Limitation**: The `1.00` accuracy applies **strictly to this `600`-ticket synthetic dataset**, which contains `248` duplicate `(subject + description)` phrase stems across variations. This score does **not** represent real-world customer complaint difficulty.

---

## 6. DVC Tracking Explanation

- **Tracked Inputs & Outputs**: Raw dataset (`data/raw/tickets.csv.dvc`), processed splits (`data/processed/train.csv`, `test.csv`), and serialized model (`models/ticket_router_model.pkl`) are ignored in Git (`.gitignore`) and tracked via MD5 hashes in [`dvc.yaml`](dvc.yaml) and [`dvc.lock`](dvc.lock).
- **Isolated Storage & Cache**: Configured in [`.dvc/config`](.dvc/config) pointing to Google Drive `/content/drive/MyDrive/TicketRouter-Faculty-Lab/dvc-storage` and explicit cache `/content/drive/MyDrive/TicketRouter-Faculty-Lab/dvc-cache`.
- **Pipeline Fix Applied**: Added missing `params:` (`preprocess`, `train`) and `metrics:` (`faculty_metrics.json`) declarations to `dvc.yaml` so parameter edits automatically trigger `dvc repro`, and confirmed idempotent second-run caching (`Data and pipelines are up to date.`).
- **Drive Access Note**: Because DVC remote binaries reside on personal Google Drive storage, a fresh GitHub clone alone cannot run `dvc pull` without Drive access—see [`documentation/REPRODUCIBILITY_GUIDE.md`](documentation/REPRODUCIBILITY_GUIDE.md) to regenerate data cleanly inside Colab.

---

## 7. MLflow Experiment Tracking

Three finished runs were verified in the isolated Drive database (`sqlite:////content/drive/MyDrive/TicketRouter-Faculty-Lab/mlflow/mlflow.db`):

| Experiment Name | Run ID | Run Name | Metrics Recorded | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| `ticket-router-fde-lab` | `7b78763e296c4344ac34b05a8e600395` | `tfidf-logistic-regression` | `acc=1.0`, `macro_f1=1.0` | Parameterized `dvc repro` training run (`params.yaml`) |
| `ticket-router-fde-lab` | `6b3879c1cb684ef69e2441c941cbbcb6` | `tfidf-logistic-regression` | `acc=1.0`, `macro_f1=1.0` | Initial standalone baseline training run |
| `ticket-router-faculty-env-test` | `159248b44db24b33aab6887d094fc41a` | `environment-test` | `acc=0.95`, `macro_f1=0.92` | **Illustrative setup smoke test only** (`purpose=setup-validation`) |

For privacy and repository hygiene, `mlflow.db` and large model binaries are **not** uploaded here; sanitized logs live in [`evidence/mlflow_runs_summary.md`](evidence/mlflow_runs_summary.md).

---

## 8. Repository Navigation

| Path | Description |
| :--- | :--- |
| [`notebooks/Ticket_Router_Student_Executed.ipynb`](notebooks/Ticket_Router_Student_Executed.ipynb) | Complete executed Google Colab notebook (`44` executed cells, confusion matrix plot, outputs preserved) |
| [`src/preprocess.py`](src/preprocess.py) & [`src/train.py`](src/train.py) | Parameterized cleaning/split script and TF-IDF + Logistic Regression MLflow training script |
| [`dvc.yaml`](dvc.yaml), [`dvc.lock`](dvc.lock), [`params.yaml`](params.yaml) | Declarative DVC DAG (`tickets.csv.dvc` -> `preprocess` -> `train`), locked MD5 checksums, and YAML config |
| [`metrics/faculty_metrics.json`](metrics/faculty_metrics.json) | Tracked DVC & Git evaluation metrics JSON |
| [`evidence/`](evidence/mlflow_runs_summary.md) | Captured Colab CLI verification outputs (`dvc_status.txt`, `dvc_dag.txt`, `dvc_metrics.txt`, `git_history.txt`, MLflow summary) |
| [`documentation/FACULTY_LAB_GUIDE.md`](documentation/FACULTY_LAB_GUIDE.md) | Structured guide to the lab workflow & isolation architecture |
| [`documentation/DVC_EXPLANATION.md`](documentation/DVC_EXPLANATION.md) | Deep dive into `.dvc/config`, Drive cache, DAG, and `params:` tracking |
| [`documentation/MLFLOW_EXPLANATION.md`](documentation/MLFLOW_EXPLANATION.md) | Breakdown of the 3 logged runs, local UI security, and guarded tunnel design |
| [`documentation/EXPERIMENT_RESULTS.md`](documentation/EXPERIMENT_RESULTS.md) | Detailed class metrics, synthetic template analysis, and inference tests |
| [`documentation/REPRODUCIBILITY_GUIDE.md`](documentation/REPRODUCIBILITY_GUIDE.md) | How to reproduce locally or in Google Colab |
| [`documentation/FACULTY_VIVA_QUESTIONS.md`](documentation/FACULTY_VIVA_QUESTIONS.md) | Concise viva Q&A tailored to this lab |

---

## 9. Google Colab Usage, Reproduction & Faculty Demo Steps

1. Open [`notebooks/Ticket_Router_Student_Executed.ipynb`](notebooks/Ticket_Router_Student_Executed.ipynb) in Google Colab (recommended) or inspect saved cell outputs directly on GitHub.
2. Mount Google Drive to initialize isolated `/content/drive/MyDrive/TicketRouter-Faculty-Lab`.
3. Install [`requirements.txt`](requirements.txt) and verify DVC (`dvc remote list`) and MLflow tracking configuration.
4. Generate `data/raw/tickets.csv` (Step 18) if Drive `dvc pull` access is unavailable, then run `dvc repro` to execute `preprocess` and `train` end-to-end.
5. During a **faculty demonstration**, highlight:
   - [`evidence/dvc_dag.txt`](evidence/dvc_dag.txt) & idempotent `dvc repro` caching (`evidence/dvc_status.txt`).
   - Parameter updates in [`params.yaml`](params.yaml) driving both DVC cache invalidation and MLflow run logging.
   - The `6 x 6` Confusion Matrix rendered in [`notebooks/Ticket_Router_Student_Executed.ipynb`](notebooks/Ticket_Router_Student_Executed.ipynb) Step 27 alongside the synthetic-data `1.00` caveat.

---

## 10. Attribution

- **Original Faculty Reference Workflow**: Derived cleanly from the instructor-supplied notebook `Ticket_Router.ipynb` (`TicketRouter FDE + MLOps` lab).
- **Student Execution, Security Hardening, Pipeline Fixes & Documentation**: Sirish Chandra Yellanki (`ysirishchandra-lgtm`), Department of Computer Science and Engineering, Keshav Memorial College of Engineering.
