# Sanitized MLflow Experiment Runs Summary

Extracted from `/content/drive/MyDrive/TicketRouter-Faculty-Lab/mlflow/mlflow.db` after Colab execution completed (`3` total logged runs across `2` active isolated experiments; raw SQLite database and serialized artifact binaries are excluded from this public repository for privacy and repository hygiene).

## Experiment 1: `ticket-router-fde-lab` (Real Synthetic-Dataset Training Runs)

| Run # | Run ID | Run Name | Status | Algorithm & Parameters | Metrics |
| :---: | :--- | :--- | :---: | :--- | :--- |
| **1** | `6b3879c1cb684ef69e2441c941cbbcb6` | `tfidf-logistic-regression` | `FINISHED` | `LogisticRegression`, `TF-IDF`, `max_features=5000`, `ngram_range=1,2`, `C=1.0`, `train=480`, `test=120` | `accuracy=1.0`, `precision_weighted=1.0`, `recall_weighted=1.0`, `f1_weighted=1.0`, `macro_f1=1.0` |
| **2** | `7b78763e296c4344ac34b05a8e600395` | `tfidf-logistic-regression` | `FINISHED` | Parameterized via `params.yaml`: `LogisticRegression`, `max_features=5000`, `ngram_min=1`, `ngram_max=2`, `C=1.0`, `max_iter=1000`, `train=480`, `test=120` | `accuracy=1.0`, `precision_weighted=1.0`, `recall_weighted=1.0`, `f1_weighted=1.0`, `macro_f1=1.0` |

> **Artifact paths recorded inside isolated Drive store**: `model/ticket_router_model.pkl` (`86,636` bytes), `metrics/faculty_metrics.json` (`118` bytes), and logged scikit-learn MLmodel bundle (`model.skops`).

## Experiment 2: `ticket-router-faculty-env-test` (Illustrative Environment Smoke Test Only)

| Run ID | Run Name | Status | Tags | Parameters | Illustrative Smoke Metrics |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `159248b44db24b33aab6887d094fc41a` | `environment-test` | `FINISHED` | `purpose=setup-validation`, `synthetic_smoke_test=true` | `model=environment-smoke-test`, `environment=google-colab` | `accuracy=0.95`, `macro_f1=0.92` |

> **Warning**: The `0.95` and `0.92` metrics in `environment-test` are hardcoded smoke-test verification numbers from Step 13 (`Ticket_Router_Student_Executed.ipynb`) to verify SQLite MLflow logging worked—they are **not** model evaluation measurements.
