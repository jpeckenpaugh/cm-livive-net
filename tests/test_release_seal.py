from __future__ import annotations

import subprocess
import sys
import tomllib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_default_config_valid() -> None:
    config_path = REPO_ROOT / "config" / "default.toml"
    assert config_path.is_file()
    with config_path.open("rb") as f:
        cfg = tomllib.load(f)
    assert cfg["project"]["name"] == "cm-livive-net"
    assert cfg["sealing"]["schema"] == "corpus-release-seal/v1"


def test_cafe_marte_seal_verifies() -> None:
    manifest = REPO_ROOT / "releases" / "cafe-marte-v1" / "manifest.json"
    assert manifest.is_file()
    result = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "release_seal.py"), "verify", str(manifest)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr


def test_aurelia_civic_seal_verifies() -> None:
    manifest = REPO_ROOT / "releases" / "aurelia-civic-v1" / "manifest.json"
    assert manifest.is_file()
    result = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "release_seal.py"), "verify", str(manifest)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
