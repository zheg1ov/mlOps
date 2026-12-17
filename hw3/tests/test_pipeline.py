"""Unit tests for the pure Python parts of the DVC pipeline."""

import sys
import tempfile
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC))

from common import read_json, read_numbers, write_numbers  # noqa: E402
from evaluate import evaluate  # noqa: E402
from prepare import prepare  # noqa: E402
from split import split_data  # noqa: E402
from train import train  # noqa: E402


class PipelineTest(unittest.TestCase):
    """Check deterministic transformations and validation errors."""

    def test_pipeline_outputs_expected_metric(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            raw = root / "raw.csv"
            clean = root / "clean.csv"
            train_data = root / "train.csv"
            test_data = root / "test.csv"
            model = root / "model.json"
            metrics = root / "metrics.json"

            write_numbers(raw, list(range(1, 11)))
            self.assertEqual(prepare(raw, clean, min_value=3), 8)
            self.assertEqual(split_data(clean, train_data, test_data, 0.25), (6, 2))
            self.assertEqual(train(train_data, model), 5.5)
            self.assertEqual(evaluate(model, test_data, metrics), 4.0)
            self.assertEqual(read_json(metrics), {"mae": 4.0})

    def test_invalid_split_ratio_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "clean.csv"
            write_numbers(source, [1, 2, 3])
            with self.assertRaisesRegex(ValueError, "strictly between"):
                split_data(source, root / "train.csv", root / "test.csv", 1.0)

    def test_read_numbers_rejects_empty_dataset(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.csv"
            path.write_text("", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Dataset is empty"):
                read_numbers(path)


if __name__ == "__main__":
    unittest.main()
