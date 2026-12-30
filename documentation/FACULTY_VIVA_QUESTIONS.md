# Faculty Viva Questions & Concise Answers

1. **What is the goal of the TicketRouter Faculty Lab?**  
   To demonstrate an end-to-end reproducible MLOps workflow—combining Git, DVC data/pipeline versioning, YAML parameter management (`params.yaml`), TF-IDF + Logistic Regression classification, `.pkl` serialization, and MLflow tracking—in an isolated workspace.

2. **Why did TF-IDF + Logistic Regression achieve `1.0000` accuracy here when real-world TicketRouter accuracy is around `55%`?**  
   This lab uses a `600`-ticket synthetic dataset generated from `60` templates combined with `8` short sentences (`248` exact duplicate `(subject+description)` texts exist). Because similar phrasing appears in both the `480` training and `120` test rows, the classifier scores `1.00`. Real customer tickets are much noisier and varied.

3. **How does DVC keep Git clean in this repository?**  
   Large/generated files (`data/raw/tickets.csv`, `data/processed/*.csv`, `models/ticket_router_model.pkl`) are excluded via `.gitignore`. Git commits only small pointer/pipeline files (`tickets.csv.dvc`, `dvc.yaml`, `dvc.lock`, `params.yaml`), while Google Drive stores the binary blobs (`dvc push`).

4. **What is the difference between `dvc-storage` and `dvc-cache` in `.dvc/config`?**  
   `dvc-storage` is the remote repository target used by `dvc push` / `dvc pull`. `dvc-cache` is DVC's content-addressed hash cache directory persisted on Google Drive so Colab resets do not lose cached pipeline hashes.

5. **What DVC configuration bug was fixed compared to the original reference notebook?**  
   The original `dvc.yaml` did not declare `params: - preprocess` or `params: - train`, so changing `params.yaml` alone would not automatically re-trigger `dvc repro`. Our `dvc.yaml` declares both parameter blocks and tracks `metrics/faculty_metrics.json`.

6. **How do we know `dvc repro` caching actually works?**  
   Step 36 (`dvc repro`) executed `preprocess` and `train` and locked checksums in `dvc.lock`; Step 37 (`dvc repro`) ran immediately after with no changes and skipped both stages cleanly (`Data and pipelines are up to date.`).

7. **Why are there three runs in MLflow, and why does `environment-test` show `0.95` and `0.92`?**  
   `159248b4...` (`environment-test` in experiment `ticket-router-faculty-env-test`) is strictly an illustrative SQLite smoke test with hardcoded dummy numbers (`purpose=setup-validation`, `synthetic_smoke_test=true`). Runs `6b3879c1...` and `7b78763e...` in experiment `ticket-router-fde-lab` are the two genuine `tfidf-logistic-regression` training runs (`accuracy=1.0`, `macro_f1=1.0`).

8. **Why is `mlflow.db` excluded from GitHub and why was Cloudflare tunneling kept disabled (`False`)?**  
   Raw SQLite databases (`mlflow.db`) and unrestricted public tunnels (`0.0.0.0` + Cloudflare) risk leaking internal metadata or allowing unauthorized writes. Keeping Colab MLflow bound to `127.0.0.1` and publishing sanitized summaries ensures repository security.
