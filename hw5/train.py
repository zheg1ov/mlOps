"""Train several classifiers and track comparable runs in MLflow."""

import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import mlflow
import mlflow.sklearn
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay, accuracy_score
from sklearn.model_selection import train_test_split


def run(hidden_label: str, c_value: float) -> str:
    """Train one deterministic run and return its run id."""
    x, y = load_digits(return_X_y=True)
    x_train, x_test, y_train, y_test = train_test_split(
        x / 16.0, y, test_size=0.2, random_state=42, stratify=y
    )
    model = LogisticRegression(C=c_value, max_iter=500, random_state=42)
    with mlflow.start_run(run_name=f"digits-{hidden_label}") as active:
        model.fit(x_train, y_train)
        predictions = model.predict(x_test)
        accuracy = accuracy_score(y_test, predictions)
        mlflow.log_params({"C": c_value, "label": hidden_label, "seed": 42})
        mlflow.log_metric("test_accuracy", accuracy)

        output = Path("artifacts")
        output.mkdir(exist_ok=True)
        figure_path = output / f"confusion-{active.info.run_id}.png"
        ConfusionMatrixDisplay.from_predictions(y_test, predictions)
        plt.tight_layout()
        plt.savefig(figure_path)
        plt.close()
        mlflow.log_artifact(figure_path)
        mlflow.sklearn.log_model(model, name="model", input_example=x_test[:2])
        print(json.dumps({"run_id": active.info.run_id, "accuracy": accuracy}))
        return active.info.run_id


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tracking-uri", default="http://127.0.0.1:5000")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    mlflow.set_tracking_uri(args.tracking_uri)
    mlflow.set_experiment("hw5-digits")
    for label, c_value in (("small", 0.1), ("baseline", 1.0), ("large", 10.0)):
        run(label, c_value)
