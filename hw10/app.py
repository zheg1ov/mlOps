"""FastAPI inference service for the persisted Iris model."""

import os
from contextlib import asynccontextmanager
from pathlib import Path

import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field


class IrisFeatures(BaseModel):
    sepal_length: float = Field(gt=0)
    sepal_width: float = Field(gt=0)
    petal_length: float = Field(gt=0)
    petal_width: float = Field(gt=0)


@asynccontextmanager
async def lifespan(app: FastAPI):
    path = Path(os.getenv("MODEL_PATH", "/models/v1/model.joblib"))
    app.state.model = joblib.load(path)
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(features: IrisFeatures):
    values = [
        [
            features.sepal_length,
            features.sepal_width,
            features.petal_length,
            features.petal_width,
        ]
    ]
    prediction = int(app.state.model.predict(values)[0])
    probabilities = app.state.model.predict_proba(values)[0].tolist()
    return {
        "class_id": prediction,
        "class_name": ["setosa", "versicolor", "virginica"][prediction],
        "probabilities": probabilities,
    }
