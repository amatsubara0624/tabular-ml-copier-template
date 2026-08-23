"""Fail static checks if obvious secret literals enter tracked project files."""

from __future__ import annotations

import re
from pathlib import Path

PATTERNS = [
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
]


def main() -> None:
    for path in Path(".").rglob("*"):
        if path.is_file() and ".git" not in path.parts:
            text = path.read_text(errors="ignore")
            if any(pattern.search(text) for pattern in PATTERNS):
                raise SystemExit(f"secret-like literal found in {path}")


if __name__ == "__main__":
    main()
