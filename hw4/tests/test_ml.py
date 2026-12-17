"""Tests demonstrating assertions, parametrization and fixtures."""

import pytest

from ml import accuracy, make_batches, scale


@pytest.mark.parametrize(
    ("correct", "total", "expected"),
    [(8, 10, 0.8), (0, 0, 0.0), (3, 3, 1.0)],
)
def test_accuracy(correct: int, total: int, expected: float) -> None:
    assert accuracy(correct, total) == expected


@pytest.mark.parametrize(("correct", "total"), [(-1, 3), (4, 3), (1, -1)])
def test_accuracy_rejects_invalid_counts(correct: int, total: int) -> None:
    with pytest.raises(ValueError, match="0 <= correct"):
        accuracy(correct, total)


def test_batches_include_remainder(dataset: list[int]) -> None:
    assert make_batches(dataset, 2) == [[1, 2], [3, 4], [5]]


def test_batch_size_must_be_positive(dataset: list[int]) -> None:
    with pytest.raises(ValueError, match="positive"):
        make_batches(dataset, 0)


def test_scale() -> None:
    assert scale([2, 4, 8]) == [0.25, 0.5, 1.0]


def test_scale_all_zeroes() -> None:
    assert scale([0, 0]) == [0.0, 0.0]


def test_scale_rejects_empty_input() -> None:
    with pytest.raises(ValueError, match="must not be empty"):
        scale([])
