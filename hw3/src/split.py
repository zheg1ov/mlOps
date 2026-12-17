"""Split ordered data into deterministic train and test partitions."""

from pathlib import Path

from common import read_json, read_numbers, write_numbers


def split_data(
    clean_path: Path,
    train_path: Path,
    test_path: Path,
    test_ratio: float,
) -> tuple[int, int]:
    """Split data without shuffling and return train/test row counts."""
    if not 0 < test_ratio < 1:
        raise ValueError("test_ratio must be strictly between 0 and 1")

    numbers = read_numbers(clean_path)
    cut = int(len(numbers) * (1 - test_ratio))
    if cut == 0 or cut == len(numbers):
        raise ValueError("test_ratio produces an empty partition")

    train_numbers = numbers[:cut]
    test_numbers = numbers[cut:]
    write_numbers(train_path, train_numbers)
    write_numbers(test_path, test_numbers)
    return len(train_numbers), len(test_numbers)


if __name__ == "__main__":
    params = read_json(Path("params.json"))["split"]
    train_count, test_count = split_data(
        Path("data/clean.csv"),
        Path("data/train.csv"),
        Path("data/test.csv"),
        float(params["test_ratio"]),
    )
    print(f"Split data into {train_count} train and {test_count} test rows")
