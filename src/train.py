
import json
import os
from pathlib import Path

import joblib
import mlflow
import mlflow.sklearn
import pandas as pd
import yaml
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parents[1]

with open(ROOT / "params.yaml", encoding="utf-8") as f:
    params = yaml.safe_load(f)

TRAIN_FILE = ROOT / "data/processed/train.csv"
TEST_FILE = ROOT / "data/processed/test.csv"
MODEL_DIR = ROOT / "models"
METRICS_DIR = ROOT / "metrics"

TRACKING_URI = os.getenv(
    "MLFLOW_TRACKING_URI",
    "sqlite:////content/drive/MyDrive/TicketRouter-Faculty-Lab/mlflow/mlflow.db",
)
ARTIFACT_ROOT = "file:///content/drive/MyDrive/TicketRouter-Faculty-Lab/mlflow/artifacts"

mlflow.set_tracking_uri(TRACKING_URI)
EXPERIMENT_NAME = "ticket-router-fde-lab"
if mlflow.get_experiment_by_name(EXPERIMENT_NAME) is None:
    mlflow.create_experiment(EXPERIMENT_NAME, artifact_location=ARTIFACT_ROOT)
mlflow.set_experiment(EXPERIMENT_NAME)


def main():
    train_df = pd.read_csv(TRAIN_FILE)
    test_df = pd.read_csv(TEST_FILE)

    X_train, y_train = train_df["text"], train_df["queue"]
    X_test, y_test = test_df["text"], test_df["queue"]

    config = params["train"]

    model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                max_features=config["max_features"],
                ngram_range=(config["ngram_min"], config["ngram_max"]),
                sublinear_tf=True,
            ),
        ),
        (
            "classifier",
            LogisticRegression(
                C=config["regularization_C"],
                max_iter=config["max_iter"],
                random_state=42,
            ),
        ),
    ])

    with mlflow.start_run(run_name="tfidf-logistic-regression"):
        mlflow.log_params({
            **config,
            "training_records": len(train_df),
            "testing_records": len(test_df),
        })
        mlflow.set_tag("workspace", "ticketrouter_faculty_lab")

        model.fit(X_train, y_train)
        predictions = model.predict(X_test)

        metrics = {
            "accuracy": float(accuracy_score(y_test, predictions)),
            "precision_weighted": float(precision_score(y_test, predictions, average="weighted", zero_division=0)),
            "recall_weighted": float(recall_score(y_test, predictions, average="weighted", zero_division=0)),
            "f1_weighted": float(f1_score(y_test, predictions, average="weighted", zero_division=0)),
            "macro_f1": float(f1_score(y_test, predictions, average="macro", zero_division=0)),
        }

        mlflow.log_metrics(metrics)

        MODEL_DIR.mkdir(parents=True, exist_ok=True)
        METRICS_DIR.mkdir(parents=True, exist_ok=True)

        model_path = MODEL_DIR / "ticket_router_model.pkl"
        metrics_path = METRICS_DIR / "faculty_metrics.json"

        joblib.dump(model, model_path)
        metrics_path.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")

        mlflow.log_artifact(str(model_path), artifact_path="model")
        mlflow.log_artifact(str(metrics_path), artifact_path="metrics")
        mlflow.sklearn.log_model(sk_model=model, name="ticket-router-model")

        print("Model evaluation:")
        for name, value in metrics.items():
            print(f"{name}: {value:.4f}")
        print("\nClassification report:")
        print(classification_report(y_test, predictions))


if __name__ == "__main__":
    main()
