from __future__ import annotations

import sys
from types import SimpleNamespace
from typing import Any

from {{ package_name }}.services.provenance import collect_provenance, log_provenance


def test_tracking_uri_is_not_collected_or_logged(monkeypatch: Any) -> None:
    sentinel = "mlflow-uri-sensitive-sentinel"
    monkeypatch.setenv("MLFLOW_TRACKING_URI", sentinel)
    provenance = collect_provenance(model_name="baseline", seed=42, feature_set="approved")
    assert "mlflow_tracking_uri" not in provenance
    provenance["mlflow_tracking_uri"] = sentinel
    logged: dict[str, str] = {}
    monkeypatch.setitem(
        sys.modules,
        "mlflow",
        SimpleNamespace(log_params=lambda params: logged.update(params)),
    )

    log_provenance(provenance)

    assert "mlflow_tracking_uri" not in logged
    assert sentinel not in logged.values()
    assert logged["model_name"] == "baseline"
