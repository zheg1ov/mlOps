"""Load a registry model by version or alias and make one prediction."""

import argparse

import mlflow
import mlflow.pyfunc
import numpy as np

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("uri", help="For example models:/iris-model@champion")
    parser.add_argument("--tracking-uri", default="http://127.0.0.1:5000")
    args = parser.parse_args()
    mlflow.set_tracking_uri(args.tracking_uri)
    model = mlflow.pyfunc.load_model(args.uri)
    prediction = int(model.predict(np.array([[6.1, 2.8, 4.7, 1.2]]))[0])
    print({"uri": args.uri, "class": ["setosa", "versicolor", "virginica"][prediction]})
