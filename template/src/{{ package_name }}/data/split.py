"""Deterministic, leakage-aware train/validation/test splitting."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split


@dataclass(frozen=True)
class DatasetSplits:
    train: pd.DataFrame
    validation: pd.DataFrame
    test: pd.DataFrame


def stratified_splits(
    frame: pd.DataFrame,
    target: str,
    *,
    test_size: float = 0.2,
    validation_size: float = 0.2,
    seed: int = 42,
) -> DatasetSplits:
    """Create deterministic stratified splits without using test for tuning."""
    if target not in frame:
        raise KeyError(f"target column not found: {target}")
    if not 0 < test_size < 1 or not 0 < validation_size < 1:
        raise ValueError("split sizes must be between 0 and 1")
    train_val, test = train_test_split(
        frame, test_size=test_size, random_state=seed, stratify=frame[target]
    )
    relative_validation = validation_size / (1 - test_size)
    train, validation = train_test_split(
        train_val,
        test_size=relative_validation,
        random_state=seed,
        stratify=train_val[target],
    )
    return DatasetSplits(
        train=train.reset_index(drop=True),
        validation=validation.reset_index(drop=True),
        test=test.reset_index(drop=True),
    )


def positive_preserving_sample(
    frame: pd.DataFrame,
    target: str,
    *,
    max_rows: int = 5000,
    seed: int = 42,
) -> pd.DataFrame:
    """Cap CPU model inputs while retaining every positive row when possible."""
    if len(frame) <= max_rows:
        return frame.copy()
    positive = frame[frame[target] == 1]
    if len(positive) >= max_rows:
        return positive.sample(n=max_rows, random_state=seed).reset_index(drop=True)
    negative = frame[frame[target] != 1]
    needed = max_rows - len(positive)
    sampled_negative = negative.sample(n=needed, random_state=seed)
    return (
        pd.concat([positive, sampled_negative], ignore_index=True)
        .sample(frac=1, random_state=seed)
        .reset_index(drop=True)
    )


def prior_probability_correction(
    probabilities: np.ndarray,
    *,
    sampled_positive_rate: float,
    population_positive_rate: float,
) -> np.ndarray:
    """Correct probabilities after negative down-sampling using prior odds."""
    if not 0 < sampled_positive_rate < 1 or not 0 < population_positive_rate < 1:
        raise ValueError("positive rates must be between 0 and 1")
    clipped = np.clip(np.asarray(probabilities, dtype=float), 1e-7, 1 - 1e-7)
    sampled_odds = clipped / (1 - clipped)
    prior_ratio = (population_positive_rate / (1 - population_positive_rate)) / (
        sampled_positive_rate / (1 - sampled_positive_rate)
    )
    corrected_odds = sampled_odds * prior_ratio
    return np.asarray(corrected_odds / (1 + corrected_odds), dtype=float)
