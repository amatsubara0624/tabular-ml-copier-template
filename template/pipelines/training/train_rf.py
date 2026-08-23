"""Train a deterministic RandomForest baseline on approved features."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from {{ package_name }}.models.baselines import random_forest


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("data/features/features.parquet"))
    parser.add_argument("--output", type=Path, default=Path("reports/analyses/rf-model.txt"))
    args = parser.parse_args()
    frame = pd.read_parquet(args.input)
    target = frame.pop("Class")
    model = random_forest()
    model.fit(frame, target)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("RandomForest baseline trained.\n", encoding="utf-8")


if __name__ == "__main__":
    main()
