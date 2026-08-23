from {{ package_name }}.evaluation.metrics import classification_metrics


def test_metrics_include_primary_and_calibration() -> None:
    metrics = classification_metrics([0, 1, 0, 1], [0.1, 0.9, 0.2, 0.8])
    assert metrics["average_precision"] == 1.0
    assert "brier_score" in metrics
    assert "confusion_matrix" in metrics
