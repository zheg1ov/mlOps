"""Find the best completed MLflow run by test accuracy."""

import argparse

import mlflow

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tracking-uri", default="http://127.0.0.1:5000")
    args = parser.parse_args()
    mlflow.set_tracking_uri(args.tracking_uri)
    experiment = mlflow.get_experiment_by_name("hw5-digits")
    if experiment is None:
        raise SystemExit("Experiment hw5-digits does not exist")
    runs = mlflow.search_runs(
        [experiment.experiment_id],
        filter_string="attributes.status = 'FINISHED'",
        order_by=["metrics.test_accuracy DESC"],
        max_results=1,
    )
    if runs.empty:
        raise SystemExit("No completed runs")
    print(runs[["run_id", "metrics.test_accuracy", "params.C"]].to_string(index=False))
