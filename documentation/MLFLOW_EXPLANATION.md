# MLflow Experiment Tracking Explanation

## 1. Isolated SQLite Storage Architecture

During Colab execution, MLflow (`v3.19.0`) logged runs to an isolated Drive-backed SQLite database:
- **Tracking URI**: `sqlite:////content/drive/MyDrive/TicketRouter-Faculty-Lab/mlflow/mlflow.db`
- **Artifact Location**: `file:///content/drive/MyDrive/TicketRouter-Faculty-Lab/mlflow/artifacts`

For security and repository hygiene, neither `mlflow.db` (`1,044,480` bytes) nor binary artifact blobs (`model.skops`, `.pkl`) are checked into this public GitHub repository. Only sanitized verification summaries are published in [`../evidence/mlflow_runs_summary.md`](../evidence/mlflow_runs_summary.md).

---

## 2. All Three Observed MLflow Runs

### Experiment 1: `ticket-router-fde-lab` (Real Synthetic Training Runs — Experiment ID `2`)

1. **Run 1 (`6b3879c1cb684ef69e2441c941cbbcb6`) — Standalone Training (`Step 26`)**:
   - **Status**: `FINISHED`
   - **Parameters Logged**: `algorithm=LogisticRegression`, `vectorizer=TF-IDF`, `max_features=5000`, `ngram_range=1,2`, `regularization_C=1.0`, `training_records=480`, `testing_records=120`
   - **Metrics Logged**: `accuracy=1.0`, `precision_weighted=1.0`, `recall_weighted=1.0`, `f1_weighted=1.0`, `macro_f1=1.0`
   - **Artifacts**: `model/ticket_router_model.pkl`, `metrics/faculty_metrics.json`, logged sklearn model (`m-762ce9ebba83454288362d81d2e015ec`)

2. **Run 2 (`7b78763e296c4344ac34b05a8e600395`) — Parameterized `dvc repro` Run (`Step 36`)**:
   - **Status**: `FINISHED`
   - **Parameters Logged (from `params.yaml`)**: `algorithm=LogisticRegression`, `max_features=5000`, `ngram_min=1`, `ngram_max=2`, `regularization_C=1.0`, `max_iter=1000`, `training_records=480`, `testing_records=120`
   - **Metrics Logged**: `accuracy=1.0`, `precision_weighted=1.0`, `recall_weighted=1.0`, `f1_weighted=1.0`, `macro_f1=1.0`
   - **Artifacts**: `model/ticket_router_model.pkl`, `metrics/faculty_metrics.json`, logged sklearn model (`m-025b38c0a8514af8947424759a9c7635`)

### Experiment 2: `ticket-router-faculty-env-test` (Smoke Test — Experiment ID `1`)

3. **Run 3 (`159248b44db24b33aab6887d094fc41a`) — `environment-test` (`Step 13`)**:
   - **Status**: `FINISHED`
   - **Tags**: `purpose=setup-validation`, `synthetic_smoke_test=true`
   - **Parameters**: `model=environment-smoke-test`, `environment=google-colab`
   - **Metrics**: `accuracy=0.95`, `macro_f1=0.92`
   - **Important Clarification**: These two metrics (`0.95`, `0.92`) are hardcoded validation constants used exclusively to verify MLflow SQLite table creation and write access—they do **not** come from model training.

---

## 3. Local MLflow Server & Cloudflare Security Choice

In Step 15 of [`notebooks/Ticket_Router_Student_Executed.ipynb`](../notebooks/Ticket_Router_Student_Executed.ipynb), `mlflow server` was bound strictly to `127.0.0.1:5000` (`MLflow ready: 200`), and Step 16 kept `ENABLE_CLOUDFLARE_TUNNEL = False` so an unauthenticated writable MLflow UI was never exposed publicly on `*.trycloudflare.com`. Step 17 terminated the server cleanly.
