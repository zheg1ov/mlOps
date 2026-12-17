"""Tests demonstrating isolation of an external dependency."""

import pytest

import ml


def test_average_score(monkeypatch) -> None:
    def fake_download() -> list[float]:
        return [3.0, 4.0, 5.0]

    monkeypatch.setattr(ml, "download_scores", fake_download)
    assert ml.average_score() == 4.0


def test_download_scores_parses_response(monkeypatch) -> None:
    class FakeResponse:
        def raise_for_status(self) -> None:
            return None

        def json(self) -> list[int]:
            return [2, 4]

    monkeypatch.setattr(ml.requests, "get", lambda *args, **kwargs: FakeResponse())
    assert ml.download_scores("https://scores.test") == [2.0, 4.0]


def test_download_scores_rejects_non_list(monkeypatch) -> None:
    class FakeResponse:
        def raise_for_status(self) -> None:
            return None

        def json(self) -> dict[str, int]:
            return {"score": 2}

    monkeypatch.setattr(ml.requests, "get", lambda *args, **kwargs: FakeResponse())
    with pytest.raises(TypeError, match="JSON list"):
        ml.download_scores()


def test_average_score_rejects_empty_response(monkeypatch) -> None:
    monkeypatch.setattr(ml, "download_scores", lambda: [])
    with pytest.raises(ValueError, match="empty list"):
        ml.average_score()
