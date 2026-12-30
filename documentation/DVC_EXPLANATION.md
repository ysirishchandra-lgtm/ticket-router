# DVC Pipeline & Storage Explanation

## 1. Configuration (`.dvc/config`)

The isolated DVC setup in [`.dvc/config`](../.dvc/config) configures both a **Drive remote storage** and an **explicit Drive cache directory**:

```ini
[core]
    remote = storage
[cache]
    dir = /content/drive/MyDrive/TicketRouter-Faculty-Lab/dvc-cache
['remote "storage"']
    url = /content/drive/MyDrive/TicketRouter-Faculty-Lab/dvc-storage
```

- **Remote storage** (`dvc-storage`) stores uploaded content-addressed dataset and model blobs when `dvc push` runs (`1` raw CSV + `3` pipeline outputs = `4` tracked files).
- **Explicit cache** (`dvc-cache`) persists MD5 file links on Google Drive across Colab disconnects (`7` files present during final Colab audit).

---

## 2. Raw Dataset Pointer (`data/raw/tickets.csv.dvc`)

Instead of committing `tickets.csv` (`85,004` bytes) into Git history, `dvc add data/raw/tickets.csv` generated:
- [`data/raw/.gitignore`](../data/raw/.gitignore) (`/tickets.csv`)
- [`data/raw/tickets.csv.dvc`](../data/raw/tickets.csv.dvc) recording MD5 `4a82d2f1640152c8b40dfb876053e7d8` and `size: 85004`.

---

## 3. Declarative Pipeline (`dvc.yaml` and `dvc.lock`)

Our [`dvc.yaml`](../dvc.yaml) defines a 2-stage DAG (`tickets.csv.dvc -> preprocess -> train`):

1. **`preprocess` stage**:
   - **Command**: `python src/preprocess.py`
   - **Dependencies**: `src/preprocess.py`, `data/raw/tickets.csv`
   - **Parameters**: `params.yaml -> preprocess` (`test_size: 0.2`, `random_state: 42`)
   - **Outputs**: `data/processed/train.csv` (`66,563` B, MD5 `545d57502c6643333610f3b68ff55153`), `data/processed/test.csv` (`16,646` B, MD5 `f36971f1fc7eff404a3f0ff21fae4973`)
2. **`train` stage**:
   - **Command**: `python src/train.py`
   - **Dependencies**: `src/train.py`, `data/processed/train.csv`, `data/processed/test.csv`
   - **Parameters**: `params.yaml -> train` (`LogisticRegression`, `max_features: 5000`, `ngram_min: 1`, `ngram_max: 2`, `regularization_C: 1.0`, `max_iter: 1000`)
   - **Outputs**: `models/ticket_router_model.pkl` (`86,636` B, MD5 `9629fbc3413f4353a024158cc8bd0a04`)
   - **Metrics (`cache: false`)**: `metrics/faculty_metrics.json` (`118` B, MD5 `c495957acb3c833fe715a718d8db03d9`)

### Important Repair Applied (`params:` Tracking)
In the reference notebook, `dvc.yaml` lacked `params:` entries after `params.yaml` was introduced, meaning editing `params.yaml` alone would not automatically re-run DVC stages. Adding `params:` under both `preprocess` and `train` fixed true parameter reactivity, verified in [`dvc.lock`](../dvc.lock).

---

## 4. Reproducibility & Google Drive Limitation

Verified CLI outputs captured in [`../evidence/dvc_dag.txt`](../evidence/dvc_dag.txt), [`../evidence/dvc_status.txt`](../evidence/dvc_status.txt) (`Data and pipelines are up to date.`), and [`../evidence/dvc_metrics.txt`](../evidence/dvc_metrics.txt).

> **Important Note on Cloning From GitHub**: Because DVC remote `storage` points to a private Google Drive path (`/content/drive/MyDrive/TicketRouter-Faculty-Lab/dvc-storage`), a fresh clone without Drive mount access cannot run `dvc pull`. To reproduce independently without Drive access, generate `data/raw/tickets.csv` using Step 18 of [`notebooks/Ticket_Router_Student_Executed.ipynb`](../notebooks/Ticket_Router_Student_Executed.ipynb) and run `dvc repro`.
