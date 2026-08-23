"""Evaluate baseline models on a leakage-aware held-out test split."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from {{ package_name }}.data.split import stratified_splits
from {{ package_name }}.evaluation.metrics import classification_metrics
from {{ package_name }}.models.baselines import random_forest
from {{ package_name }}.models.lightgbm_model import lightgbm_classifier


def evaluate(
    input_path: Path = Path("data/features/features.parquet"),
    output: Path = Path("reports/analyses/metrics.json"),
) -> None:
    frame = pd.read_parquet(input_path)
    splits = stratified_splits(frame, "Class", seed=42)
    x_train = splits.train.drop(columns=["Class"])
    y_train = splits.train["Class"]
    x_test = splits.test.drop(columns=["Class"])
    y_test = splits.test["Class"]

    model_results: dict[str, dict[str, object]] = {}
    results: dict[str, object] = {
        "dataset": str(input_path),
        "seed": 42,
        "test_rows": int(len(splits.test)),
        "models": model_results,
    }
    for name, model in {
        "random_forest": random_forest(),
        "lightgbm": lightgbm_classifier(),
    }.items():
        model.fit(x_train, y_train)
        probabilities = model.predict_proba(x_test)[:, 1]
        model_results[name] = classification_metrics(y_test, probabilities)

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    evaluate()
