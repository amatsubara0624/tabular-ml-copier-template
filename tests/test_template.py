"""Static and Copier render checks for the template repository."""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

import pytest


ROOT = Path(__file__).parents[1]


def _render(destination: Path, *extra: str) -> None:
    copier = os.environ.get("COPIER", "copier")
    subprocess.run(
        [copier, "copy", str(ROOT), str(destination), "--defaults", *extra],
        check=True,
        capture_output=True,
        text=True,
    )


@pytest.mark.parametrize("slug", ["tabular-ml-project", "fraud-check"])
def test_copier_render(tmp_path: Path, slug: str) -> None:
    destination = tmp_path / slug
    try:
        _render(destination, "--data", f"project_slug={slug}")
    except FileNotFoundError:
        pytest.skip("Copier is not installed in this environment")
    files = list(destination.rglob("*"))
    text = "\n".join(
        path.read_text(errors="ignore")
        for path in files
        if path.is_file() and path.suffix != ".sql"
    )
    assert not re.search(r"\{\{\s*[A-Za-z_]", text)
    assert "KAGGLE_API_TOKEN=" not in text
    compose = (destination / "compose.yaml").read_text()
    assert "/var/run/docker.sock" not in compose
    assert "network_mode: none" in compose
    answers = (destination / ".copier-answers.yml").read_text()
    assert "https://github.com/amatsubara0624/tabular-ml-copier-template.git" in answers
    assert "/Users/" not in answers
    assert "/home/" not in answers


def test_template_has_no_secret_literals() -> None:
    secret_pattern = re.compile(
        r"(?:\bsk-[A-Za-z0-9]{20,}|\bghp_[A-Za-z0-9]{20,}|\bAKIA[0-9A-Z]{16}|password\s*[:=]\s*['\"][^$])",
        re.I,
    )
    for path in ROOT.rglob("*"):
        if path.is_file() and path != Path(__file__) and ".git" not in path.parts:
            assert not secret_pattern.search(path.read_text(errors="ignore")), path


def test_docker_build_context_is_allowlisted() -> None:
    dockerignore = (ROOT / "template" / ".dockerignore").read_text().splitlines()
    assert dockerignore == ["*", "!pyproject.toml", "!README.md", "!src/", "!src/**"]
    dockerfile = (ROOT / "template" / "infra" / "docker" / "Dockerfile").read_text()
    assert "COPY . ." not in dockerfile


def test_new_project_launcher_rejects_invalid_slug() -> None:
    launcher = ROOT / "scripts" / "new-tabular-project"
    result = subprocess.run(
        [str(launcher), "Invalid_Slug"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 64
    assert "Invalid project slug" in result.stderr
