"""LightGBM and Optuna helpers."""

from __future__ import annotations

from typing import Any

import numpy as np
import optuna
from lightgbm import LGBMClassifier
from sklearn.metrics import average_precision_score
from sklearn.model_selection import StratifiedKFold


def lightgbm_classifier(seed: int = 42, **overrides: Any) -> LGBMClassifier:
    params: dict[str, Any] = {
        "n_estimators": 300,
        "learning_rate": 0.05,
        "num_leaves": 31,
        "class_weight": "balanced",
        "random_state": seed,
        "n_jobs": -1,
        "verbosity": -1,
    }
    params.update(overrides)
    return LGBMClassifier(**params)


def tune_lightgbm(
    features: Any,
    target: Any,
    *,
    seed: int = 42,
    n_trials: int = 10,
) -> dict[str, Any]:
    """Tune LightGBM on stratified training folds using Average Precision."""
    if n_trials < 1:
        raise ValueError("n_trials must be positive")
    splitter = StratifiedKFold(n_splits=3, shuffle=True, random_state=seed)
    x_values = np.asarray(features)
    y_values = np.asarray(target)

    def objective(trial: optuna.Trial) -> float:
        model = lightgbm_classifier(
            seed=seed,
            n_estimators=trial.suggest_int("n_estimators", 100, 500),
            learning_rate=trial.suggest_float("learning_rate", 0.01, 0.2, log=True),
            num_leaves=trial.suggest_int("num_leaves", 15, 63),
            min_child_samples=trial.suggest_int("min_child_samples", 10, 100),
        )
        scores: list[float] = []
        for train_index, validation_index in splitter.split(x_values, y_values):
            model.fit(x_values[train_index], y_values[train_index])
            probabilities = np.asarray(model.predict_proba(x_values[validation_index]))[:, 1]
            scores.append(float(average_precision_score(y_values[validation_index], probabilities)))
        return float(np.mean(scores))

    study = optuna.create_study(
        direction="maximize",
        sampler=optuna.samplers.TPESampler(seed=seed),
    )
    study.optimize(objective, n_trials=n_trials)
    return {"seed": seed, **study.best_params, "best_average_precision": study.best_value}
