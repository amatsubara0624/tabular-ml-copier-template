import pytest

from {{ package_name }}.models.tabicl_model import (
    TabICLConfigurationError,
    tabicl_cpu_sample_cap,
    tabicl_test_sample_cap,
)


def test_tabicl_caps_are_positive(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TABICL_CPU_SAMPLE_CAP", "5000")
    monkeypatch.setenv("TABICL_TEST_SAMPLE_CAP", "2000")
    assert tabicl_cpu_sample_cap() == 5000
    assert tabicl_test_sample_cap() == 2000


def test_tabicl_cap_rejects_invalid_values(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TABICL_CPU_SAMPLE_CAP", "0")
    with pytest.raises(TabICLConfigurationError):
        tabicl_cpu_sample_cap()
