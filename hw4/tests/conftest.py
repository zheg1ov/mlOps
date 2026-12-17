"""Shared pytest fixtures."""

import pytest


@pytest.fixture
def dataset() -> list[int]:
    """Return a fresh ordered dataset for every test."""
    return [1, 2, 3, 4, 5]
