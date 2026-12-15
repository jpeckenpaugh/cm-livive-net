from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "scripts" / "retrieval_baseline.py"
QUESTIONS = REPO_ROOT / "evaluation" / "questions.json"
DOC_FILENAME_RE = re.compile(r"^([A-Z]{2}-[A-Z]{2,4}-\d{3})-")

# Locked baseline results for evaluation/questions.json with k=1,3,5.
# Update intentionally only when the fixture or baseline algorithm changes.
EXPECTED_RECALL = {
    "cafe-marte-v1": {"1": 5 / 7, "3": 1.0, "5": 1.0},
    "aurelia-civic-v1": {"1": 10 / 13, "3": 1.0, "5": 1.0},
}
EXPECTED_MRR = {
    "cafe-marte-v1": 6 / 7,
    "aurelia-civic-v1": 0.884615,
}


def _run_baseline(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--questions", str(QUESTIONS), *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )


def _run_json(*args: str) -> dict:
    result = _run_baseline("--json", *args)
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def _manifest_doc_ids(manifest_rel: str) -> set[str]:
    manifest = json.loads((REPO_ROOT / manifest_rel).read_text(encoding="utf-8"))
    doc_ids: set[str] = set()
    for entry in manifest["files"]:
        path = entry["path"]
        if "/documents/markdown/" in path and path.endswith(".md"):
            match = DOC_FILENAME_RE.match(path.rsplit("/", 1)[-1])
            assert match, path
            doc_ids.add(match.group(1))
    return doc_ids


def test_fixture_schema_expected_ids_and_controls() -> None:
    data = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    assert data["schema"] == "retrieval-baseline-questions/v1"
    releases = data["releases"]
    assert [release["release"] for release in releases] == ["cafe-marte-v1", "aurelia-civic-v1"]
    for release in releases:
        docs = _manifest_doc_ids(release["manifest"])
        assert docs
        seen_ids: set[str] = set()
        answerable_count = 0
        control_count = 0
        for query in release["queries"]:
            assert query["id"] not in seen_ids
            seen_ids.add(query["id"])
            assert query["question"].strip()
            expected = query["expected_doc_ids"]
            assert isinstance(expected, list)
            assert set(expected) <= docs
            assert len(expected) == len(set(expected))
            pointers = query.get("pointer_doc_ids", [])
            assert set(pointers) <= docs
            if query.get("unanswerable", False):
                control_count += 1
                assert query["control_type"] in {"intentional_unknown", "out_of_domain"}
                assert expected == [], "unanswerable control must not have expected document IDs"
                assert "control_type" in query
            else:
                answerable_count += 1
                assert expected, "answerable question must list expected document IDs"
                assert "control_type" not in query
        assert answerable_count >= 5
        assert control_count >= 3


def test_expected_recall_and_mrr_per_release() -> None:
    report = _run_json("--k", "1", "3", "5")
    assert report["schema"] == "retrieval-baseline-report/v1"
    assert report["baseline"] == "tfidf-cosine-markdown-body"
    assert report["deterministic"] is True
    assert report["abstain_threshold"] == 0.2
    by_release = {release["release"]: release for release in report["releases"]}
    assert set(by_release) == set(EXPECTED_RECALL)
    for release_id, expected_recall in EXPECTED_RECALL.items():
        release = by_release[release_id]
        assert release["k_values"] == [1, 3, 5]
        for k, value in expected_recall.items():
            assert release["recall_at_k"][k] == pytest.approx(value, abs=1e-9)
        assert release["mrr"] == pytest.approx(EXPECTED_MRR[release_id], abs=1e-5)
        assert release["answerable_count"] == len(release["queries"])
        assert release["control_count"] == len(release["controls"])
        query_ids = {row["id"] for row in release["queries"]}
        control_ids = {row["id"] for row in release["controls"]}
        assert query_ids.isdisjoint(control_ids)
    assert by_release["cafe-marte-v1"]["document_count"] == 10
    assert by_release["aurelia-civic-v1"]["document_count"] == 24


def test_controls_reported_separately_without_counting_answers() -> None:
    fixture = {release["release"]: release for release in json.loads(QUESTIONS.read_text(encoding="utf-8"))["releases"]}
    report = _run_json("--k", "1", "3", "5")
    for release in report["releases"]:
        docs = _manifest_doc_ids(fixture[release["release"]]["manifest"])
        assert release["controls"], release["release"]
        summary = release["control_summary"]
        assert summary["count"] == len(release["controls"])
        assert summary["abstained_at_threshold"] + summary["not_abstained_at_threshold"] == summary["count"]
        assert "excluded from Recall@k" in summary["note"]
        for row in release["controls"]:
            assert row["control_type"] in {"intentional_unknown", "out_of_domain"}
            assert row["expected_doc_ids"] == []
            assert row["counted_as_answered"] is False
            assert set(row["pointer_docs_in_top_k"]) <= set(row["pointer_doc_ids"])
            assert set(row["top_doc_ids"]) <= docs


def test_repeated_runs_are_byte_identical() -> None:
    first = _run_baseline("--json")
    second = _run_baseline("--json")
    assert first.returncode == second.returncode == 0
    assert first.stdout == second.stdout
    assert first.stderr == second.stderr == ""


def test_release_filter_and_k_selection() -> None:
    report = _run_json("--release", "cafe-marte-v1", "--k", "1", "3")
    assert [release["release"] for release in report["releases"]] == ["cafe-marte-v1"]
    release = report["releases"][0]
    assert release["k_values"] == [1, 3]
    assert set(release["recall_at_k"]) == {"1", "3"}
    assert all(len(row["retrieved_doc_ids"]) <= 3 for row in release["queries"])


def test_unknown_release_and_k_are_rejected() -> None:
    unknown = _run_baseline("--release", "not-a-release")
    assert unknown.returncode == 2
    assert "unknown release" in unknown.stderr
    bad_k = _run_baseline("--k", "0")
    assert bad_k.returncode == 2
    assert "positive integers" in bad_k.stderr


def test_control_with_expected_id_is_rejected(tmp_path: Path) -> None:
    data = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    control = next(
        query for query in data["releases"][0]["queries"] if query.get("unanswerable", False)
    )
    control["expected_doc_ids"] = ["CM-OPS-002"]
    bad_fixture = tmp_path / "questions.json"
    bad_fixture.write_text(json.dumps(data), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--questions", str(bad_fixture)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 2
    assert "must have an empty 'expected_doc_ids'" in result.stderr


def test_missing_expected_document_id_is_rejected(tmp_path: Path) -> None:
    data = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    answerable = next(
        query for query in data["releases"][0]["queries"] if not query.get("unanswerable", False)
    )
    answerable["expected_doc_ids"] = ["CM-NOT-999"]
    bad_fixture = tmp_path / "questions.json"
    bad_fixture.write_text(json.dumps(data), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--questions", str(bad_fixture)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 2
    assert "absent from release" in result.stderr


def test_both_original_seals_still_verify() -> None:
    for manifest_rel in ("releases/cafe-marte-v1/manifest.json", "releases/aurelia-civic-v1/manifest.json"):
        result = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "release_seal.py"), "verify", manifest_rel],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0, result.stdout + result.stderr
        assert "PASS" in result.stdout
