"""Runtime wrapper for commercial-use TabICL validation."""

from __future__ import annotations

import os
import tempfile
from pathlib import Path
from typing import Any

import pandas as pd

from {{ package_name }}.data.split import positive_preserving_sample


class TabICLConfigurationError(RuntimeError):
    """Raised when TabICL runtime configuration is invalid."""


def _positive_int(name: str, default: str, *, maximum: int | None = None) -> int:
    raw = os.getenv(name, default)
    try:
        value = int(raw)
    except ValueError as exc:
        raise TabICLConfigurationError(f"{name} must be an integer") from exc
    if value < 1 or (maximum is not None and value > maximum):
        bound = f" and at most {maximum}" if maximum is not None else ""
        raise TabICLConfigurationError(f"{name} must be between 1{bound}")
    return value


def tabicl_cpu_sample_cap() -> int:
    """Return the positive-preserving CPU training cap."""
    return _positive_int("TABICL_CPU_SAMPLE_CAP", "5000")


def tabicl_test_sample_cap() -> int:
    """Return the positive-preserving evaluation cap."""
    return _positive_int("TABICL_TEST_SAMPLE_CAP", "2000")


def fit_local_tabicl(
    frame: pd.DataFrame, target: str, *, seed: int = 42
) -> tuple[Any, pd.DataFrame]:
    """Fit TabICLv2 on a positive-preserving, CPU-bounded training frame."""
    try:
        from tabicl import TabICLClassifier
    except ImportError as exc:
        raise TabICLConfigurationError(
            "Install the optional tabicl dependency with: uv sync --group tabicl"
        ) from exc

    sampled = positive_preserving_sample(frame, target, max_rows=tabicl_cpu_sample_cap(), seed=seed)
    features = sampled.drop(columns=[target])
    labels = sampled[target]
    offload_dir = Path(
        os.getenv("TABICL_DISK_OFFLOAD_DIR", str(Path(tempfile.gettempdir()) / "tabicl-offload"))
    )
    offload_dir.mkdir(parents=True, exist_ok=True)
    model = TabICLClassifier(
        n_estimators=_positive_int("TABICL_N_ESTIMATORS", "1"),
        batch_size=_positive_int("TABICL_BATCH_SIZE", "8"),
        device=os.getenv("TABICL_DEVICE", "cpu"),
        use_amp=os.getenv("TABICL_USE_AMP", "false").lower() == "true",
        offload_mode=os.getenv("TABICL_OFFLOAD_MODE", "disk"),
        disk_offload_dir=str(offload_dir),
        checkpoint_version=os.getenv(
            "TABICL_CHECKPOINT_VERSION", "tabicl-classifier-v2-20260212.ckpt"
        ),
        random_state=seed,
    )
    model.fit(features, labels)
    return model, sampled
