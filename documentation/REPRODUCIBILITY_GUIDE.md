# Reproducibility Guide

This guide explains how to inspect or re-run the TicketRouter Faculty Lab starting from a fresh clone of `https://github.com/ysirishchandra-lgtm/ticket-router`.

---

## Important Note About DVC Remote Storage

In [`.dvc/config`](../.dvc/config), the DVC remote and cache point to private Google Drive directories created during the original Colab run:
- Remote `storage`: `/content/drive/MyDrive/TicketRouter-Faculty-Lab/dvc-storage`
- Cache `dir`: `/content/drive/MyDrive/TicketRouter-Faculty-Lab/dvc-cache`

Therefore, **cloning this GitHub repository alone will not download `tickets.csv` or `ticket_router_model.pkl`** unless you have Drive access to those folders. You can still reproduce the exact experiment deterministically using **Option A** (with Google Drive access) or **Option B** (standalone fresh reproduction).

---

## Option A — Reproducing With Original Google Drive DVC Access (Colab)

1. Open Google Colab and mount Google Drive:
   ```python
   from google.colab import drive
   drive.mount("/content/drive")
   ```
2. Clone the repository into `/content/ticketrouter_faculty_lab` and install dependencies:
   ```bash
   git clone https://github.com/ysirishchandra-lgtm/ticket-router.git /content/ticketrouter_faculty_lab
   cd /content/ticketrouter_faculty_lab
   pip install -r requirements.txt
   ```
3. Restore the DVC-tracked dataset and model from Drive:
   ```bash
   dvc pull
   dvc status
   ```

---

## Option B — Standalone Deterministic Reproduction (No Drive Remote Required)

1. Upload [`../notebooks/Ticket_Router_Student_Executed.ipynb`](../notebooks/Ticket_Router_Student_Executed.ipynb) to Google Colab (free Python 3 CPU runtime).
2. Run **Parts 2–7** (`Steps 1–19`) step-by-step to mount your own Google Drive, configure your own DVC remote/cache and isolated MLflow DB, and regenerate the identical `600`-row synthetic dataset (`random.seed(42)`, expected MD5 `4a82d2f1640152c8b40dfb876053e7d8`).
3. Alternatively, after generating `data/raw/tickets.csv` via Step 18 inside a cloned folder, update `.dvc/config` (`dvc remote add -f -d storage <your_local_or_drive_path>`) and run:
   ```bash
   dvc repro
   dvc metrics show
   ```
4. Verify processed splits match [`../dvc.lock`](../dvc.lock) (`480` train, `120` test) and [`../metrics/faculty_metrics.json`](../metrics/faculty_metrics.json) reports `1.0000` on the synthetic split.
