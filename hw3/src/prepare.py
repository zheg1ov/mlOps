"""Filter the source dataset using the configured minimum value."""

from pathlib import Path

from common import read_json, read_numbers, write_numbers


def prepare(raw_path: Path, clean_path: Path, min_value: int) -> int:
    """Keep values greater than or equal to ``min_value`` and return row count."""
    kept = [number for number in read_numbers(raw_path) if number >= min_value]
    write_numbers(clean_path, kept)
    return len(kept)


if __name__ == "__main__":
    params = read_json(Path("params.json"))["prepare"]
    row_count = prepare(
        Path("data/raw.csv"),
        Path("data/clean.csv"),
        int(params["min_value"]),
    )
    print(f"Prepared {row_count} rows")
