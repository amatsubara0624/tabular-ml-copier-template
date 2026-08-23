import pytest

from {{ package_name }}.models.tabpfn_gate import (
    TabPFNConfigurationError,
    require_tabpfn_access,
)


def test_tabpfn_requires_ack_and_token(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("TABPFN_NONCOMMERCIAL_ACK", raising=False)
    monkeypatch.delenv("TABPFN_TOKEN", raising=False)
    with pytest.raises(TabPFNConfigurationError):
        require_tabpfn_access()


def test_tabpfn_gate_does_not_print_token(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TABPFN_NONCOMMERCIAL_ACK", "1")
    monkeypatch.setenv("TABPFN_TOKEN", "runtime-only-test-token")
    require_tabpfn_access()
