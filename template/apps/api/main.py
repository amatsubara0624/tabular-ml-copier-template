"""Minimal prediction API with an explicit threshold policy."""

from __future__ import annotations

from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="{{ project_name }} API", version="0.1.0")


class PredictionRequest(BaseModel):
    features: dict[str, float] = Field(default_factory=dict)


class PredictionResponse(BaseModel):
    probability: float
    decision: int | None = None
    model: str = "unloaded"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/model-info")
def model_info() -> dict[str, Any]:
    return {"model": "unloaded", "threshold": None, "human_approved": False}


@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest) -> PredictionResponse:
    # Safe default: no implicit model or threshold is applied.
    _ = request.features
    return PredictionResponse(probability=0.0)
