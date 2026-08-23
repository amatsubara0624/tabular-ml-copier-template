"""Validate TabICLv2 on a deterministic Kaggle-data holdout."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import pandas as pd

from {{ package_name }}.data.split import positive_preserving_sample, stratified_splits
from {{ package_name }}.evaluation.metrics import classification_metrics
from {{ package_name }}.models.tabicl_model import fit_local_tabicl, tabicl_test_sample_cap


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("data/features/features.parquet"))
    parser.add_argument(
        "--output", type=Path, default=Path("reports/analyses/tabicl_metrics.json")
    )
    args = parser.parse_args()

    frame = pd.read_parquet(args.input)
    splits = stratified_splits(frame, "Class", seed=42)
    model, sampled_train = fit_local_tabicl(splits.train, "Class", seed=42)
    sampled_test = positive_preserving_sample(
        splits.test, "Class", max_rows=tabicl_test_sample_cap(), seed=42
    )
    features = sampled_test.drop(columns=["Class"])
    probabilities = model.predict_proba(features)[:, 1]
    metrics = classification_metrics(sampled_test["Class"], probabilities)
    result = {
        "model": "TabICLv2",
        "checkpoint_version": os.getenv(
            "TABICL_CHECKPOINT_VERSION", "tabicl-classifier-v2-20260212.ckpt"
        ),
        "dataset": str(args.input),
        "seed": 42,
        "train_rows": int(len(sampled_train)),
        "test_rows": int(len(sampled_test)),
        "metrics": metrics,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
