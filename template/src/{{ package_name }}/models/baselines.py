"""Baseline model factories."""

from __future__ import annotations

from sklearn.ensemble import RandomForestClassifier


def random_forest(seed: int = 42) -> RandomForestClassifier:
    return RandomForestClassifier(
        n_estimators=200,
        class_weight="balanced",
        random_state=seed,
        n_jobs=-1,
    )
