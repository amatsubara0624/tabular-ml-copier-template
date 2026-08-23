"""Download the sample dataset into the external secure raw directory."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path


def main() -> None:
    token = os.getenv("KAGGLE_API_TOKEN")
    raw_root = os.getenv("SECURE_RAW_ROOT")
    if not token:
        raise SystemExit("KAGGLE_API_TOKEN must be injected via 1Password")
    if not raw_root:
        raise SystemExit("SECURE_RAW_ROOT must point outside the repository")
    destination = Path(raw_root) / "{{ project_slug }}"
    destination.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["KAGGLE_API_TOKEN"] = token
    subprocess.run(
        [
            "kaggle",
            "datasets",
            "download",
            "mlg-ulb/creditcardfraud",
            "--unzip",
            "-p",
            str(destination),
        ],
        check=True,
        env=env,
    )


if __name__ == "__main__":
    main()
