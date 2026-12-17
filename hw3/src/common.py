"""Shared file helpers for the DVC demonstration pipeline."""

import json
from pathlib import Path
from typing import Any


def read_numbers(path: Path) -> list[int]:
    """Read one integer per non-empty line and reject an empty dataset."""
    numbers = [
        int(line) for line in path.read_text(encoding="utf-8").splitlines() if line
    ]
    if not numbers:
        raise ValueError(f"Dataset is empty: {path}")
    return numbers


def write_numbers(path: Path, numbers: list[int]) -> None:
    """Write integers with a stable LF-separated representation."""
    if not numbers:
        raise ValueError(f"Refusing to write an empty dataset: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(map(str, numbers)) + "\n", encoding="utf-8", newline="\n")


def read_json(path: Path) -> dict[str, Any]:
    """Read a JSON object from disk."""
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise TypeError(f"Expected a JSON object in {path}")
    return value


def write_json(path: Path, value: dict[str, Any]) -> None:
    """Write deterministic, human-readable JSON."""
    path.write_text(
        json.dumps(value, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )
