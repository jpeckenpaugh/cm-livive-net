from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFESTS = ["cafe-marte-v1", "aurelia-civic-v1"]


def _copy_repo_tree(tmp_path: Path, manifest_name: str, *, include_git: bool = True) -> tuple[Path, Path]:
    """Copy only what verify needs: git metadata/tags, script, manifest, scoped files."""
    manifest_source = REPO_ROOT / "releases" / manifest_name / "manifest.json"
    manifest = json.loads(manifest_source.read_text(encoding="utf-8"))
    target = tmp_path / manifest_name
    target.mkdir(parents=True, exist_ok=True)
    if include_git:
        shutil.copytree(REPO_ROOT / ".git", target / ".git")
    scripts_dir = target / "scripts"
    scripts_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(REPO_ROOT / "scripts" / "release_seal.py", scripts_dir / "release_seal.py")
    manifest_rel = Path("releases") / manifest_name / "manifest.json"
    (target / manifest_rel).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(manifest_source, target / manifest_rel)
    for scope in manifest["scope"]:
        source = REPO_ROOT / scope
        destination = target / scope
        if source.is_dir():
            shutil.copytree(source, destination)
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
    return target, target / manifest_rel


def _run_verify(repo: Path, manifest: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(repo / "scripts" / "release_seal.py"), "--repo", str(repo), "verify", str(manifest)],
        cwd=repo,
        capture_output=True,
        text=True,
    )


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


@pytest.mark.parametrize("manifest_name", MANIFESTS)
def test_copied_tree_verifies(tmp_path: Path, manifest_name: str) -> None:
    repo, manifest = _copy_repo_tree(tmp_path, manifest_name)
    result = _run_verify(repo, manifest)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "PASS" in result.stdout


@pytest.mark.parametrize("manifest_name", MANIFESTS)
def test_tampered_sealed_file_fails(tmp_path: Path, manifest_name: str) -> None:
    repo, manifest = _copy_repo_tree(tmp_path, manifest_name)
    manifest_data = json.loads(manifest.read_text(encoding="utf-8"))
    sealed_file = next(
        repo / entry["path"]
        for entry in manifest_data["files"]
        if "/documents/markdown/" in entry["path"] and entry["path"].endswith(".md")
    )
    sealed_file.write_bytes(sealed_file.read_bytes() + b"\n")
    result = _run_verify(repo, manifest)
    assert result.returncode == 1
    assert "FAIL" in result.stdout
    assert "mismatch: files" in result.stdout
    assert "mismatch: merkle_root" in result.stdout


def test_tampered_manifest_body_fails(tmp_path: Path) -> None:
    repo, manifest = _copy_repo_tree(tmp_path, "cafe-marte-v1")
    manifest_data = json.loads(manifest.read_text(encoding="utf-8"))
    manifest_data["corpus"] = "cafe-marte-tampered"
    manifest.write_text(json.dumps(manifest_data, indent=2) + "\n", encoding="utf-8")
    result = _run_verify(repo, manifest)
    assert result.returncode == 1
    assert "FAIL" in result.stdout
    assert "top-level seal does not match the manifest body" in result.stdout


def test_unexpected_new_file_in_sealed_dir_fails(tmp_path: Path) -> None:
    repo, manifest = _copy_repo_tree(tmp_path, "cafe-marte-v1")
    unexpected = repo / "scenarios" / "cafe-marte" / "documents" / "markdown" / "CM-FAKE-999-unexpected.md"
    unexpected.write_text("# Unexpected file\n", encoding="utf-8")
    result = _run_verify(repo, manifest)
    assert result.returncode == 1
    assert "FAIL" in result.stdout
    assert "mismatch: file_count" in result.stdout
    assert "mismatch: files" in result.stdout


def test_verify_without_git_fails_cleanly(tmp_path: Path) -> None:
    repo, manifest = _copy_repo_tree(tmp_path, "cafe-marte-v1", include_git=False)
    result = _run_verify(repo, manifest)
    assert result.returncode == 1
    assert "FAIL" in result.stdout
    assert "git metadata unavailable" in result.stdout
    assert "Traceback" not in result.stderr
