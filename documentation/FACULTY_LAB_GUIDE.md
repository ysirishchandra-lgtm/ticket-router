# Faculty Lab Guide (`TicketRouter — Faculty MLOps Lab`)

**Student**: Sirish Chandra Yellanki (`ysirishchandra-lgtm`)  
**Institution**: Keshav Memorial College of Engineering (CSE)  
**Colab Execution Environment**: Python `3.13.18` on Google Colab Linux (`x86_64`), Google Drive mounted at `/content/drive`  

---

## 1. Purpose of This Lab

This repository records an end-to-end, reproducible MLOps experiment built in Google Colab from the faculty-provided `Ticket_Router.ipynb` lab workflow. It demonstrates how **Git**, **DVC**, **YAML parameter configuration**, **Scikit-learn (`TF-IDF + LogisticRegression`)**, and **MLflow** work together on a self-contained synthetic support ticket dataset (`600` records across `6` queues).

---

## 2. Isolated Lab Architecture

All execution happened inside dedicated, non-production paths so the deployed TicketRouter production application remained completely untouched:

| Resource | Faculty Lab Path Used in Colab |
| :--- | :--- |
| **Colab Working Directory** | `/content/ticketrouter_faculty_lab` |
| **DVC Remote Storage** | `/content/drive/MyDrive/TicketRouter-Faculty-Lab/dvc-storage` |
| **DVC Cache Directory** | `/content/drive/MyDrive/TicketRouter-Faculty-Lab/dvc-cache` |
| **MLflow SQLite Backend** | `sqlite:////content/drive/MyDrive/TicketRouter-Faculty-Lab/mlflow/mlflow.db` |
| **MLflow Artifact Store** | `file:///content/drive/MyDrive/TicketRouter-Faculty-Lab/mlflow/artifacts` |

---

## 3. Executed Lab Workflow Summary (`18` Parts / `44` Code Cells)

1. **Setup & Isolation (`Steps 1–4`)**: Mounted Google Drive cleanly (`drive.mount('/content/drive')`), created `/content/ticketrouter_faculty_lab`, installed pinned requirements (`pandas 2.2.3`, `scikit-learn 1.6.1`, `pyyaml 6.0.5`, `joblib 1.6.0`, `mlflow 3.19.0`, `dvc 3.68.0`, `matplotlib 3.10.0`).
2. **Safe Git Setup (`Steps 5–7`)**: Initialized local `main` branch (`ysirishchandra-lgtm`) without writing PAT credentials to `.git/config`, keeping automatic remote push disabled during lab runs.
3. **DVC Configuration (`Steps 8–11`)**: Initialized `.dvc`, configured Drive `storage` remote and Drive `dvc-cache`, and verified status (`3.68.0`).
4. **MLflow Setup & Local Dashboard (`Steps 12–17`)**: Created `ticket-router-faculty-env-test` and verified local `mlflow server` health (`HTTP 200` on `127.0.0.1:5000`) while keeping public `try_cloudflare` disabled for security.
5. **Synthetic Data & DVC Add (`Steps 18–21`)**: Generated `600` balanced tickets (`data/raw/tickets.csv`, MD5 `4a82d2f1640152c8b40dfb876053e7d8`), pushed to Drive DVC remote, and committed metadata locally (`98093a7`).
6. **Preprocessing, TF-IDF & Training (`Steps 22–28`)**: Built `src/preprocess.py` (`480` train / `120` test stratified), ran educational TF-IDF n-gram demo, trained TF-IDF + Logistic Regression (`src/train.py`), plotted the `6 x 6` Confusion Matrix, and verified standalone `.pkl` inference (`86,636` bytes).
7. **Parameterized DVC Pipeline (`Steps 29–41`)**: Externalized hyperparameters into `params.yaml`, declared `params:` and `metrics:` cleanly in `dvc.yaml`, verified `dvc dag`, executed `dvc repro` -> `dvc.lock`, verified second-run cache skipping, pushed `3` outputs to Drive remote (`dvc push`), and committed locally (`4be43a4`).

---

## 4. Security & Engineering Fixes Over Reference Notebook

- Added missing `drive.mount("/content/drive")` before creating Drive paths.
- Removed hardcoded instructor Git identity (`scott2srikanth1`, `ticketrouter-fde`) and `.git/config` credential headers.
- Fixed missing `params:` keys in `dvc.yaml` so edits to `params.yaml` properly invalidate DVC pipeline stages.
- Fixed incomplete `git add` after `dvc repro` so `dvc.yaml`, `dvc.lock`, `.gitignore`, and `metrics/faculty_metrics.json` were all tracked cleanly.
- Bound Colab's test MLflow UI strictly to `127.0.0.1` instead of public `0.0.0.0` + unrestricted Cloudflare exposure.
