"""Train local TabPFN only after an explicit non-commercial runtime gate."""

import argparse
from pathlib import Path

import pandas as pd

from {{ package_name }}.models.tabpfn_gate import fit_local_tabpfn


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("data/features/features.parquet"))
    args = parser.parse_args()
    try:
        frame = pd.read_parquet(args.input)
        _, sampled = fit_local_tabpfn(frame, "Class")
    except ImportError as exc:
        raise SystemExit(
            "Install the optional tabpfn dependency with: uv sync --group tabpfn"
        ) from exc
    print(f"TabPFN local fit completed on {len(sampled)} positive-preserving rows.")


if __name__ == "__main__":
    main()
