"""Generate a Markdown report from recorded metrics; never invent metrics."""

from __future__ import annotations

import json
from pathlib import Path


def render(
    metrics_path: Path = Path("reports/analyses/metrics.json"),
    output: Path = Path("reports/report.md"),
) -> None:
    if not metrics_path.is_file():
        raise FileNotFoundError(f"No metrics found at {metrics_path}; run evaluation first.")
    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
    lines = [
        "# {{ project_name }} 評価レポート / Evaluation report",
        "",
        "評価指標は実測予測から生成しています。モデル採用と閾値選択は人が決めます。",
        "",
        "Metrics are generated from evaluated predictions. Model adoption and "
        "threshold selection remain human decisions.",
        "",
    ]
    models = metrics.get("models")
    tabicl_sample_note: str | None = None
    if isinstance(models, dict):
        tabicl_path = metrics_path.with_name("tabicl_metrics.json")
        if tabicl_path.is_file():
            tabicl = json.loads(tabicl_path.read_text(encoding="utf-8"))
            tabicl_metrics = tabicl.get("metrics")
            if isinstance(tabicl_metrics, dict):
                models = {**models, "tabicl": tabicl_metrics}
                train_rows = tabicl.get("train_rows")
                test_rows = tabicl.get("test_rows")
                if isinstance(train_rows, int) and isinstance(test_rows, int):
                    tabicl_sample_note = (
                        "TabICLは陽性保持の上限サンプルを使用: "
                        f"学習{train_rows}行、テスト{test_rows}行。 / "
                        "TabICL uses a positive-preserving capped sample: "
                        f"{train_rows} training rows and {test_rows} test rows."
                    )
        lines.extend(
            [
                "| Model | Average Precision | ROC-AUC | Precision | Recall | F1 | Brier Score |",
                "|---|---:|---:|---:|---:|---:|---:|",
            ]
        )
        for name, values in models.items():
            if isinstance(values, dict):
                lines.append(
                    "| {name} | {ap:.6f} | {roc:.6f} | {precision:.6f} | "
                    "{recall:.6f} | {f1:.6f} | {brier:.6f} |".format(
                        name=name,
                        ap=values.get("average_precision", float("nan")),
                        roc=values.get("roc_auc", float("nan")),
                        precision=values.get("precision", float("nan")),
                        recall=values.get("recall", float("nan")),
                        f1=values.get("f1", float("nan")),
                        brier=values.get("brier_score", float("nan")),
                    )
                )
    else:
        lines.extend(["| Metric | Value |", "|---|---:|"])
        for key, value in metrics.items():
            if isinstance(value, (int, float, str)):
                lines.append(f"| {key} | {value} |")
    if tabicl_sample_note:
        lines.extend(["", tabicl_sample_note])
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    render()
