"""Runtime gate for local TabPFN-3 non-commercial validation."""

from __future__ import annotations

import os

import pandas as pd

from {{ package_name }}.data.split import positive_preserving_sample


class TabPFNConfigurationError(RuntimeError):
    """Raised when the explicit non-commercial runtime gate is not satisfied."""


def require_tabpfn_access() -> None:
    """Require an explicit acknowledgement and runtime token without exposing it."""
    if os.getenv("TABPFN_NONCOMMERCIAL_ACK") != "1":
        raise TabPFNConfigurationError(
            "Set TABPFN_NONCOMMERCIAL_ACK=1 after confirming the applicable TabPFN license."
        )
    if not os.getenv("TABPFN_TOKEN"):
        raise TabPFNConfigurationError("TABPFN_TOKEN must be injected at runtime via 1Password.")


def cpu_sample_cap() -> int:
    """Return the documented CPU cap, configurable only for local testing."""
    raw = os.getenv("TABPFN_CPU_SAMPLE_CAP", "5000")
    try:
        value = int(raw)
    except ValueError as exc:
        raise TabPFNConfigurationError("TABPFN_CPU_SAMPLE_CAP must be an integer") from exc
    if value < 1 or value > 5000:
        raise TabPFNConfigurationError("TABPFN_CPU_SAMPLE_CAP must be between 1 and 5000")
    return value


def fit_local_tabpfn(
    frame: pd.DataFrame, target: str, *, seed: int = 42
) -> tuple[object, pd.DataFrame]:
    """Fit local TabPFN-3 on a positive-preserving CPU-capped training frame."""
    require_tabpfn_access()
    from tabpfn import TabPFNClassifier

    sampled = positive_preserving_sample(frame, target, max_rows=cpu_sample_cap(), seed=seed)
    labels = sampled[target]
    features = sampled.drop(columns=[target])
    model = TabPFNClassifier(device="cpu")
    model.fit(features, labels)
    return model, sampled
