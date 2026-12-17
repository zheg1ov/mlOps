"""Train a baseline constant model by averaging the training values."""

from pathlib import Path

from common import read_numbers, write_json


def train(train_path: Path, model_path: Path) -> float:
    """Save and return the mean of the training values."""
    numbers = read_numbers(train_path)
    mean = sum(numbers) / len(numbers)
    write_json(model_path, {"mean": mean})
    return mean


if __name__ == "__main__":
    model_mean = train(Path("data/train.csv"), Path("model.json"))
    print(f"Trained constant model with mean={model_mean:.2f}")
