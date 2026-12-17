"""Train and persist a versioned Iris classifier."""

import json
from pathlib import Path

import joblib
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

output = Path("/models/v1")
output.mkdir(parents=True, exist_ok=True)
x, y = load_iris(return_X_y=True)
x_train, x_test, y_train, y_test = train_test_split(x, y, random_state=42, stratify=y)
model = LogisticRegression(max_iter=500).fit(x_train, y_train)
accuracy = accuracy_score(y_test, model.predict(x_test))
joblib.dump(model, output / "model.joblib")
(output / "metadata.json").write_text(
    json.dumps({"accuracy": accuracy, "version": "v1"})
)
print(f"saved {output} accuracy={accuracy:.3f}")
