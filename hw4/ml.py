"""Small ML-oriented functions used to demonstrate pytest features."""

from collections.abc import Sequence

import requests


def accuracy(correct: int, total: int) -> float:
    """Return the fraction of correct answers, or zero for an empty sample."""
    if correct < 0 or total < 0 or correct > total:
        raise ValueError("expected 0 <= correct <= total")
    return 0.0 if total == 0 else correct / total


def make_batches[T](data: Sequence[T], batch_size: int) -> list[list[T]]:
    """Split a sequence into ordered batches, including a short final batch."""
    if batch_size <= 0:
        raise ValueError("batch_size must be positive")
    return [
        list(data[index : index + batch_size])
        for index in range(0, len(data), batch_size)
    ]


def scale(values: Sequence[float]) -> list[float]:
    """Scale non-negative values by their maximum."""
    if not values:
        raise ValueError("values must not be empty")
    biggest = max(values)
    if biggest == 0:
        return [0.0 for _ in values]
    return [value / biggest for value in values]


def download_scores(url: str = "https://example.invalid/scores") -> list[float]:
    """Download a JSON list of scores from an external service."""
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    scores = response.json()
    if not isinstance(scores, list):
        raise TypeError("score service must return a JSON list")
    return [float(score) for score in scores]


def average_score() -> float:
    """Return the mean score obtained from the external dependency."""
    scores = download_scores()
    if not scores:
        raise ValueError("score service returned an empty list")
    return sum(scores) / len(scores)
