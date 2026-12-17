"""Create the small deterministic source dataset used by the homework."""

from pathlib import Path

from common import write_numbers

RAW_DATA_PATH = Path("data/raw.csv")


def generate_raw_data(path: Path = RAW_DATA_PATH) -> None:
    """Write integers from 1 through 1000, one value per line."""
    write_numbers(path, list(range(1, 1001)))


if __name__ == "__main__":
    generate_raw_data()
    print(f"Created {RAW_DATA_PATH} with 1000 rows")
