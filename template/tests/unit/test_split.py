import numpy as np
import pandas as pd

from {{ package_name }}.data.split import (
    positive_preserving_sample,
    prior_probability_correction,
    stratified_splits,
)


def test_split_is_deterministic_and_stratified() -> None:
    frame = pd.DataFrame({"x": range(100), "Class": [0] * 90 + [1] * 10})
    first = stratified_splits(frame, "Class")
    second = stratified_splits(frame, "Class")
    pd.testing.assert_frame_equal(first.train, second.train)
    assert first.test["Class"].sum() > 0


def test_tabpfn_sample_retains_positives() -> None:
    frame = pd.DataFrame({"x": range(100), "Class": [0] * 95 + [1] * 5})
    sampled = positive_preserving_sample(frame, "Class", max_rows=20)
    assert len(sampled) == 20
    assert sampled["Class"].sum() == 5


def test_prior_correction_changes_sampled_probability() -> None:
    corrected = prior_probability_correction(
        np.array([0.5]), sampled_positive_rate=0.5, population_positive_rate=0.1
    )
    assert corrected[0] < 0.5
