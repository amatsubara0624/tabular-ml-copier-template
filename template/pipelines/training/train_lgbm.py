"""Train a LightGBM baseline; Optuna tuning is intentionally explicit."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from {{ package_name }}.models.lightgbm_model import lightgbm_classifier, tune_lightgbm


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("data/features/features.parquet"))
    parser.add_argument("--trials", type=int, default=10)
    args = parser.parse_args()
    frame = pd.read_parquet(args.input)
    target = frame.pop("Class")
    best = tune_lightgbm(frame, target, n_trials=args.trials)
    model_params = {key: value for key, value in best.items() if key != "best_average_precision"}
    lightgbm_classifier(**model_params).fit(frame, target)
    print(f"LightGBM tuned with {args.trials} trials; log parameters and metrics to MLflow.")


if __name__ == "__main__":
    main()
