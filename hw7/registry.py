"""Register reproducible Iris model versions and manage a champion alias."""

import argparse

import mlflow
import mlflow.sklearn
from mlflow import MlflowClient
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split


def register(c_value: float) -> str:
    x, y = load_iris(return_X_y=True)
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, random_state=42, stratify=y
    )
    with mlflow.start_run():
        model = LogisticRegression(C=c_value, max_iter=500).fit(x_train, y_train)
        mlflow.log_param("C", c_value)
        mlflow.log_metric("accuracy", model.score(x_test, y_test))
        info = mlflow.sklearn.log_model(
            model,
            name="model",
            registered_model_name="iris-model",
            input_example=x_test[:1],
        )
    return str(info.registered_model_version)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["register", "alias"])
    parser.add_argument("value")
    parser.add_argument("--tracking-uri", default="http://127.0.0.1:5000")
    args = parser.parse_args()
    mlflow.set_tracking_uri(args.tracking_uri)
    mlflow.set_experiment("hw7-iris")
    if args.action == "register":
        print("registered version", register(float(args.value)))
    else:
        MlflowClient().set_registered_model_alias("iris-model", "champion", args.value)
        print("champion ->", args.value)
