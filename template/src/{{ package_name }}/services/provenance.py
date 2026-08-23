"""Collect and log non-secret experiment provenance."""

from __future__ import annotations

import platform
import subprocess
from typing import Any


_LOGGABLE_PROVENANCE_KEYS = (
    "model_name",
    "seed",
    "feature_set",
    "git_sha",
    "python_version",
)


def collect_provenance(*, model_name: str, seed: int, feature_set: str) -> dict[str, Any]:
    """Return reproducibility metadata without reading or printing credentials."""
    try:
        git_sha = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], text=True, stderr=subprocess.DEVNULL
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        git_sha = "unknown"
    return {
        "model_name": model_name,
        "seed": seed,
        "feature_set": feature_set,
        "git_sha": git_sha,
        "python_version": platform.python_version(),
    }


def log_provenance(provenance: dict[str, Any]) -> None:
    """Log safe parameters to the active MLflow run."""
    import mlflow

    mlflow.log_params(
        {
            key: str(provenance[key])
            for key in _LOGGABLE_PROVENANCE_KEYS
            if key in provenance
        }
    )
