"""Validate a downloaded Kaggle CSV and write approved Parquet data."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = {"Time", "Amount", "Class"}


def approve_csv(input_path: Path, output_path: Path, manifest_path: Path) -> dict[str, object]:
    if not input_path.is_file():
        raise FileNotFoundError(input_path)
    frame = pd.read_csv(input_path)
    missing = REQUIRED_COLUMNS - set(frame.columns)
    if missing:
        raise ValueError(f"missing required columns: {sorted(missing)}")
    if frame.empty or frame["Class"].nunique() < 2:
        raise ValueError("approved data must contain both target classes")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_parquet(output_path, index=False)
    digest = hashlib.sha256(output_path.read_bytes()).hexdigest()
    manifest: dict[str, object] = {
        "source_filename": input_path.name,
        "approved_filename": output_path.name,
        "rows": int(len(frame)),
        "columns": list(frame.columns),
        "target": "Class",
        "approved_sha256": digest,
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--manifest", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(approve_csv(args.input, args.output, args.manifest), indent=2))


if __name__ == "__main__":
    main()
