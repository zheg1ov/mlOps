"""Evaluate the constant model with mean absolute error."""

from pathlib import Path

from common import read_json, read_numbers, write_json


def evaluate(model_path: Path, test_path: Path, metrics_path: Path) -> float:
    """Compute, save and return mean absolute error on the test dataset."""
    mean = float(read_json(model_path)["mean"])
    numbers = read_numbers(test_path)
    mae = sum(abs(number - mean) for number in numbers) / len(numbers)
    rounded_mae = round(mae, 2)
    write_json(metrics_path, {"mae": rounded_mae})
    return rounded_mae


if __name__ == "__main__":
    metric = evaluate(
        Path("model.json"),
        Path("data/test.csv"),
        Path("metrics.json"),
    )
    print(f"Evaluation MAE={metric:.2f}")
