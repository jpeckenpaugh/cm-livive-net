#!/usr/bin/env python3
"""Create and verify a nested Merkle seal for a corpus release.

The seal is self-referential: every file contributes a leaf of
``path + NUL + byte_length + NUL + sha256``, each directory contributes a group
root, the corpus contributes a Merkle root, and the canonical manifest body is
sealed with a top-level SHA-256. An annotated git tag carries the seal; the
commit carries the manifest.

This is a tamper-evident content seal, not an identity signature. Add a GPG or
SSH signature to the tag if authorship must be proven.

``verify`` recomputes the manifest body and every file in the manifest scope from
the working tree and checks that the source commit is an ancestor of the tag. It
does not parse or validate ``SEAL.txt`` (a human-readable stamp), and it requires
the repository's git metadata and tags to check tag ancestry.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = "corpus-release-seal/v1"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical(value) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def merkle_root(leaves: list[str]) -> str:
    if not leaves:
        return sha256_bytes(b"")
    level = [bytes.fromhex(item) for item in leaves]
    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])
        level = [hashlib.sha256(level[i] + level[i + 1]).digest() for i in range(0, len(level), 2)]
    return level[0].hex()


def git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def group_for(rel_path: str) -> str:
    parent = rel_path.rsplit("/", 1)[0] if "/" in rel_path else ""
    return parent or "."


def collect(repo: Path, scopes: list[str]) -> list[dict]:
    entries: list[dict] = []
    for scope in scopes:
        base = repo / scope
        if not base.exists():
            raise SystemExit("scope not found: {}".format(scope))
        candidates = [base] if base.is_file() else sorted(p for p in base.rglob("*") if p.is_file())
        for path in candidates:
            rel = path.relative_to(repo).as_posix()
            entries.append({"path": rel, "bytes": path.stat().st_size, "sha256": sha256_file(path)})
    entries.sort(key=lambda item: item["path"])
    seen: set[str] = set()
    for entry in entries:
        if entry["path"] in seen:
            raise SystemExit("duplicate path in scope: {}".format(entry["path"]))
        seen.add(entry["path"])
    return entries


def build_body(repo: Path, corpus: str, version: str, tag: str, scopes: list[str]) -> dict:
    files = collect(repo, scopes)
    groups: dict[str, list[dict]] = {}
    for entry in files:
        groups.setdefault(group_for(entry["path"]), []).append(entry)

    group_rows: list[dict] = []
    group_roots: list[str] = []
    for name in sorted(groups):
        members = sorted(groups[name], key=lambda item: item["path"])
        leaves = [
            sha256_bytes((item["path"] + "\0" + str(item["bytes"]) + "\0" + item["sha256"]).encode("utf-8"))
            for item in members
        ]
        root = merkle_root(leaves)
        group_roots.append(root)
        group_rows.append(
            {
                "name": name,
                "file_count": len(members),
                "bytes": sum(item["bytes"] for item in members),
                "merkle_root": root,
            }
        )

    return {
        "schema": SCHEMA,
        "corpus": corpus,
        "version": version,
        "tag": tag,
        "source_commit": git(repo, "rev-parse", "HEAD"),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "scope": scopes,
        "file_count": len(files),
        "total_bytes": sum(item["bytes"] for item in files),
        "groups": group_rows,
        "merkle_root": merkle_root(group_roots),
        "files": files,
    }


def seal_text(manifest: dict) -> str:
    lines = [
        "=" * 64,
        "  {} CORPUS {}  —  GOLD SEAL".format(manifest["corpus"].replace("-", " ").upper(), manifest["version"].upper()),
        "=" * 64,
        "  tag          {}".format(manifest["tag"]),
        "  corpus       {}".format(manifest["corpus"]),
        "  source       {}".format(manifest["source_commit"]),
        "  generated    {}".format(manifest["generated_at"]),
        "  files        {}".format(manifest["file_count"]),
        "  bytes        {}".format(manifest["total_bytes"]),
        "  merkle root  {}".format(manifest["merkle_root"]),
        "  seal         {}".format(manifest["seal"]),
        "  verify       python3 scripts/release_seal.py verify releases/{}/manifest.json".format(manifest["tag"]),
        "=" * 64,
        "",
    ]
    return "\n".join(lines)


def command_seal(args) -> int:
    repo = Path(args.repo).resolve()
    corpus = args.corpus
    tag = args.tag
    version = args.version
    if args.scope:
        scopes = args.scope
    else:
        scopes = [
            "scenarios/{}".format(corpus),
            "reports/hypervisor/{}.md".format(corpus),
            "reports/hypervisor/{}-hitl-pack.md".format(corpus),
        ]
    body = build_body(repo, corpus, version, tag, scopes)
    seal = sha256_bytes(canonical(body))
    manifest = dict(body)
    manifest["seal"] = seal

    out_dir = (repo / args.out) if args.out else (repo / "releases" / tag)
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = out_dir / "manifest.json"
    seal_path = out_dir / "SEAL.txt"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    seal_path.write_text(seal_text(manifest), encoding="utf-8")
    print("wrote {}".format(manifest_path.relative_to(repo)))
    print("wrote {}".format(seal_path.relative_to(repo)))
    print("merkle_root {}".format(manifest["merkle_root"]))
    print("seal        {}".format(manifest["seal"]))
    return 0


def command_verify(args) -> int:
    repo = Path(args.repo).resolve()
    manifest_path = Path(args.manifest)
    if not manifest_path.is_absolute():
        manifest_path = repo / manifest_path
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    seal = manifest.pop("seal", None)
    failures: list[str] = []
    if seal is None:
        failures.append("manifest has no seal")
    elif sha256_bytes(canonical(manifest)) != seal:
        failures.append("top-level seal does not match the manifest body")

    try:
        current = build_body(repo, manifest["corpus"], manifest["version"], manifest["tag"], manifest["scope"])
    except SystemExit as exc:
        failures.append(str(exc))
        current = None
    except (subprocess.CalledProcessError, FileNotFoundError):
        failures.append("git metadata unavailable in {} (verify needs the repository history and tags)".format(repo))
        current = None

    if current is not None:
        for key in ("schema", "corpus", "version", "tag", "file_count", "total_bytes", "groups", "merkle_root", "files"):
            if current.get(key) != manifest.get(key):
                failures.append("mismatch: {}".format(key))

    tag = manifest.get("tag", "")
    source = manifest.get("source_commit", "")
    try:
        tag_commit = git(repo, "rev-list", "-n", "1", tag)
        ancestor = subprocess.run(
            ["git", "-C", str(repo), "merge-base", "--is-ancestor", source, tag_commit],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if ancestor.returncode != 0:
            failures.append("source commit {} is not an ancestor of tag {}".format(source, tag))
    except (subprocess.CalledProcessError, FileNotFoundError):
        failures.append("tag not found or unreadable: {}".format(tag))

    if failures:
        print("FAIL")
        for item in failures:
            print("  - {}".format(item))
        return 1
    print("PASS")
    print("  corpus      {}".format(manifest["corpus"]))
    print("  tag         {}".format(manifest["tag"]))
    print("  files       {}".format(manifest["file_count"]))
    print("  merkle_root {}".format(manifest["merkle_root"]))
    print("  seal        {}".format(seal))
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Create and verify a nested corpus release seal.")
    parser.add_argument("--repo", default=".", help="Repository root (default: current directory)")
    sub = parser.add_subparsers(dest="command", required=True)

    seal_parser = sub.add_parser("seal", help="Generate a manifest and seal for a corpus release")
    seal_parser.add_argument("--corpus", required=True, help="Scenario slug, e.g. cafe-marte")
    seal_parser.add_argument("--version", default="v1", help="Release version label")
    seal_parser.add_argument("--tag", required=True, help="Annotated git tag that will carry the seal")
    seal_parser.add_argument("--scope", action="append", help="Path scope to include (repeatable)")
    seal_parser.add_argument("--out", help="Output directory (default: releases/<tag>)")
    seal_parser.set_defaults(func=command_seal)

    verify_parser = sub.add_parser("verify", help="Recompute and verify a sealed release manifest")
    verify_parser.add_argument("manifest", help="Path to manifest.json")
    verify_parser.set_defaults(func=command_verify)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
