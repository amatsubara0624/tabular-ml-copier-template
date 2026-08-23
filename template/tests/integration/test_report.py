import json

from reports.generate_report import render


def test_report_uses_recorded_metrics(tmp_path) -> None:
    metrics = tmp_path / "metrics.json"
    output = tmp_path / "report.md"
    metrics.write_text(json.dumps({"average_precision": 0.9, "secret": "not-a-secret"}))
    render(metrics, output)
    content = output.read_text()
    assert "0.9" in content
    assert "average_precision" in content


def test_report_adds_optional_tabicl_metrics(tmp_path) -> None:
    metrics = tmp_path / "metrics.json"
    tabicl = tmp_path / "tabicl_metrics.json"
    output = tmp_path / "report.md"
    metrics.write_text(
        json.dumps(
            {
                "models": {
                    "random_forest": {
                        "average_precision": 0.9,
                        "roc_auc": 0.9,
                        "precision": 0.9,
                        "recall": 0.9,
                        "f1": 0.9,
                        "brier_score": 0.1,
                    }
                }
            }
        )
    )
    tabicl.write_text(
        json.dumps(
            {
                "train_rows": 5000,
                "test_rows": 2000,
                "metrics": {
                    "average_precision": 0.95,
                    "roc_auc": 0.95,
                    "precision": 0.95,
                    "recall": 0.95,
                    "f1": 0.95,
                    "brier_score": 0.05,
                }
            }
        )
    )
    render(metrics, output)
    content = output.read_text()
    assert "| tabicl | 0.950000 |" in content
    assert "5000 training rows and 2000 test rows" in content
