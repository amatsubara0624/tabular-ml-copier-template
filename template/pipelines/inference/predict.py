"""Inference entrypoint placeholder with explicit model metadata."""

from __future__ import annotations

from typing import Any


def predict(
    features: dict[str, float], *, model: Any, threshold: float | None = None
) -> dict[str, Any]:
    probability = float(model.predict_proba([features])[0][1])
    result: dict[str, Any] = {"probability": probability}
    if threshold is not None:
        result["decision"] = int(probability >= threshold)
    return result
