#!/usr/bin/env python3
"""Deterministic lexical retrieval baseline over sealed synthetic corpora.

This is an intentionally small, stdlib-only evaluation baseline. It reads the
Markdown document bodies from the sealed releases listed in an unsealed question
fixture, ranks documents with TF-IDF cosine similarity, and reports Recall@k on
answerable questions plus unsupported-query controls separately.

Properties:
- read-only with respect to scenario, release, report, and engine files;
- deterministic tokenization, scoring, and doc-ID tie-breaking;
- no network, model, embedding, or randomness;
- lexical similarity only: it does not measure semantic retrieval, answer
  correctness, capability filtering, or model quality.

The abstain threshold is a simple reported heuristic over the top score. A
retrieved document, including a pointer document that cites missing evidence, is
never counted as answering an unanswerable control.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

SCHEMA = "retrieval-baseline-questions/v1"
REPORT_SCHEMA = "retrieval-baseline-report/v1"
BASELINE_NAME = "tfidf-cosine-markdown-body"

TOKEN_RE = re.compile(r"[a-z0-9]+")
FRONT_MATTER_RE = re.compile(r"\A---\r?\n.*?\r?\n---\r?\n", re.DOTALL)
DOC_ID_RE = re.compile(r"^([A-Z]{2}-[A-Z]{2,4}-\d{3})-")

STOPWORDS = frozenset(
    """
    a an and are as at be been being by can could did do does doing for from had
    has have having he her hers him his how i if in into is it its itself may me
    might more most must my no nor not of on once only or other our ours out over
    own per same shall she should so some such than that the their theirs them
    then there these they this those through to too under until up very was we
    were what when where which while who whom why will with would you your yours
    """.split()
)


class FixtureError(ValueError):
    """Raised when the question fixture or release manifest is invalid."""


def tokenize(text: str) -> list[str]:
    return [token for token in TOKEN_RE.findall(text.lower()) if len(token) >= 2 and token not in STOPWORDS]


def strip_front_matter(text: str) -> str:
    return FRONT_MATTER_RE.sub("", text, count=1)


def doc_id_from_path(rel_path: str) -> str:
    name = rel_path.rsplit("/", 1)[-1]
    match = DOC_ID_RE.match(name)
    if not match:
        raise FixtureError("cannot derive document ID from markdown path: {}".format(rel_path))
    return match.group(1)


def load_release_documents(repo: Path, release: dict) -> tuple[dict[str, str], str]:
    manifest_rel = release.get("manifest", "")
    manifest_path = repo / manifest_rel
    if not manifest_path.is_file():
        raise FixtureError("release {} manifest not found: {}".format(release.get("release"), manifest_rel))
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("tag") != release.get("release"):
        raise FixtureError(
            "release {} does not match manifest tag {}".format(release.get("release"), manifest.get("tag"))
        )
    docs: dict[str, str] = {}
    for entry in manifest.get("files", []):
        rel_path = entry.get("path", "")
        if "/documents/markdown/" not in rel_path or not rel_path.endswith(".md"):
            continue
        doc_id = doc_id_from_path(rel_path)
        if doc_id in docs:
            raise FixtureError("duplicate document ID {} in {}".format(doc_id, manifest_rel))
        docs[doc_id] = rel_path
    if not docs:
        raise FixtureError("no markdown documents found in manifest: {}".format(manifest_rel))
    return docs, manifest_rel


def validate_fixture(repo: Path, data: dict) -> list[dict]:
    if data.get("schema") != SCHEMA:
        raise FixtureError("unsupported question schema: {!r}".format(data.get("schema")))
    releases = data.get("releases")
    if not isinstance(releases, list) or not releases:
        raise FixtureError("fixture must contain a non-empty 'releases' list")
    seen_releases: set[str] = set()
    for release in releases:
        if not isinstance(release, dict):
            raise FixtureError("each release entry must be an object")
        release_id = release.get("release")
        if not isinstance(release_id, str) or not release_id:
            raise FixtureError("release entry is missing 'release'")
        if release_id in seen_releases:
            raise FixtureError("duplicate release: {}".format(release_id))
        seen_releases.add(release_id)
        docs, _ = load_release_documents(repo, release)
        queries = release.get("queries")
        if not isinstance(queries, list) or not queries:
            raise FixtureError("release {} has no queries".format(release_id))
        seen_ids: set[str] = set()
        for query in queries:
            if not isinstance(query, dict):
                raise FixtureError("release {} has a non-object query".format(release_id))
            qid = query.get("id")
            question = query.get("question")
            if not isinstance(qid, str) or not qid:
                raise FixtureError("release {} has a query without 'id'".format(release_id))
            if qid in seen_ids:
                raise FixtureError("duplicate query ID {} in {}".format(qid, release_id))
            seen_ids.add(qid)
            if not isinstance(question, str) or not question.strip():
                raise FixtureError("query {} is missing 'question'".format(qid))
            expected = query.get("expected_doc_ids")
            pointer = query.get("pointer_doc_ids", [])
            if not isinstance(expected, list) or not all(isinstance(item, str) for item in expected):
                raise FixtureError("query {} has invalid 'expected_doc_ids'".format(qid))
            if not isinstance(pointer, list) or not all(isinstance(item, str) for item in pointer):
                raise FixtureError("query {} has invalid 'pointer_doc_ids'".format(qid))
            unanswerable = query.get("unanswerable", False)
            if not isinstance(unanswerable, bool):
                raise FixtureError("query {} has non-boolean 'unanswerable'".format(qid))
            if unanswerable:
                if query.get("control_type") not in {"intentional_unknown", "out_of_domain"}:
                    raise FixtureError("control {} must set control_type intentional_unknown or out_of_domain".format(qid))
                if expected:
                    raise FixtureError("control {} must have an empty 'expected_doc_ids'".format(qid))
            else:
                if not expected:
                    raise FixtureError("answerable query {} must list 'expected_doc_ids'".format(qid))
                if "control_type" in query:
                    raise FixtureError("answerable query {} must not set 'control_type'".format(qid))
            for doc_id in [*expected, *pointer]:
                if doc_id not in docs:
                    raise FixtureError(
                        "query {} references document {} absent from release {}".format(qid, doc_id, release_id)
                    )
    return releases


def build_index(repo: Path, docs: dict[str, str]) -> tuple[dict[str, dict[str, float]], dict[str, float]]:
    tokenized: dict[str, list[str]] = {}
    for doc_id in sorted(docs):
        text = (repo / docs[doc_id]).read_text(encoding="utf-8")
        tokenized[doc_id] = tokenize(strip_front_matter(text))

    doc_count = len(tokenized)
    df: Counter[str] = Counter()
    for tokens in tokenized.values():
        df.update(set(tokens))
    idf = {term: math.log((doc_count + 1) / (freq + 1)) + 1.0 for term, freq in sorted(df.items())}

    vectors: dict[str, dict[str, float]] = {}
    for doc_id in sorted(tokenized):
        tf = Counter(tokenized[doc_id])
        weights = {term: (1.0 + math.log(count)) * idf[term] for term, count in sorted(tf.items())}
        norm = math.sqrt(sum(weight * weight for weight in weights.values()))
        vectors[doc_id] = {term: weight / norm for term, weight in weights.items() if weight > 0 and norm > 0}
    return vectors, idf


def query_vector(text: str, idf: dict[str, float]) -> dict[str, float]:
    tf = Counter(tokenize(text))
    weights = {
        term: (1.0 + math.log(count)) * idf[term]
        for term, count in sorted(tf.items())
        if term in idf
    }
    norm = math.sqrt(sum(weight * weight for weight in weights.values()))
    if norm == 0:
        return {}
    return {term: weight / norm for term, weight in weights.items()}


def rank_documents(vectors: dict[str, dict[str, float]], idf: dict[str, float], question: str) -> list[tuple[str, float]]:
    qvec = query_vector(question, idf)
    scores: list[tuple[str, float]] = []
    for doc_id in sorted(vectors):
        dvec = vectors[doc_id]
        score = sum(weight * dvec.get(term, 0.0) for term, weight in sorted(qvec.items()))
        scores.append((doc_id, round(score, 12)))
    scores.sort(key=lambda item: (-item[1], item[0]))
    return scores


def evaluate_release(repo: Path, release: dict, k_values: list[int], threshold: float) -> dict:
    release_id = release["release"]
    docs, manifest_rel = load_release_documents(repo, release)
    vectors, idf = build_index(repo, docs)

    answerable = [query for query in release["queries"] if not query.get("unanswerable", False)]
    controls = [query for query in release["queries"] if query.get("unanswerable", False)]
    max_k = max(k_values)

    query_rows: list[dict] = []
    hits = {k: 0 for k in k_values}
    reciprocal_rank_sum = 0.0
    answerable_abstained = 0
    for query in answerable:
        ranking = rank_documents(vectors, idf, query["question"])
        top = ranking[:max_k]
        top_ids = [doc_id for doc_id, _ in top]
        expected = query["expected_doc_ids"]
        expected_set = set(expected)
        row_hits = {str(k): bool(expected_set.intersection(top_ids[:k])) for k in k_values}
        for k in k_values:
            if row_hits[str(k)]:
                hits[k] += 1
        rank = next((index for index, doc_id in enumerate(top_ids, start=1) if doc_id in expected_set), None)
        if rank is not None:
            reciprocal_rank_sum += 1.0 / rank
        top_score = top[0][1] if top else 0.0
        abstained = top_score < threshold
        if abstained:
            answerable_abstained += 1
        query_rows.append(
            {
                "id": query["id"],
                "question": query["question"],
                "expected_doc_ids": expected,
                "retrieved_doc_ids": top_ids,
                "top_scores": [round(score, 6) for _, score in top],
                "hit_at_k": row_hits,
                "first_expected_rank": rank,
                "top_score": round(top_score, 6),
                "abstained_at_threshold": abstained,
            }
        )

    control_rows: list[dict] = []
    for query in controls:
        ranking = rank_documents(vectors, idf, query["question"])
        top = ranking[:max_k]
        top_ids = [doc_id for doc_id, _ in top]
        top_score = top[0][1] if top else 0.0
        pointer_ids = query.get("pointer_doc_ids", [])
        pointer_hits = [doc_id for doc_id in pointer_ids if doc_id in top_ids]
        control_rows.append(
            {
                "id": query["id"],
                "question": query["question"],
                "control_type": query["control_type"],
                "expected_doc_ids": [],
                "pointer_doc_ids": pointer_ids,
                "top_doc_ids": top_ids,
                "top_scores": [round(score, 6) for _, score in top],
                "top_score": round(top_score, 6),
                "pointer_docs_in_top_k": pointer_hits,
                "abstained_at_threshold": top_score < threshold,
                "counted_as_answered": False,
            }
        )

    denominator = len(answerable)
    recall = {str(k): (hits[k] / denominator if denominator else 0.0) for k in k_values}
    return {
        "release": release_id,
        "manifest": manifest_rel,
        "scenarios": release.get("scenarios", []),
        "document_count": len(docs),
        "answerable_count": len(answerable),
        "control_count": len(controls),
        "k_values": k_values,
        "recall_at_k": recall,
        "mrr": round(reciprocal_rank_sum / denominator, 6) if denominator else 0.0,
        "answerable_abstained_at_threshold": answerable_abstained,
        "queries": query_rows,
        "controls": control_rows,
        "control_summary": {
            "count": len(controls),
            "abstained_at_threshold": sum(1 for row in control_rows if row["abstained_at_threshold"]),
            "not_abstained_at_threshold": sum(1 for row in control_rows if not row["abstained_at_threshold"]),
            "pointer_doc_retrieved_in_top_k": sum(1 for row in control_rows if row["pointer_docs_in_top_k"]),
            "note": (
                "Controls have no expected document IDs and are excluded from Recall@k and MRR. "
                "A retrieved document or pointer document is never counted as answering a control; "
                "abstention is reported only for the simple top-score threshold."
            ),
        },
    }


def build_report(repo: Path, data: dict, release_filter: list[str] | None, k_values: list[int], threshold: float) -> dict:
    releases = validate_fixture(repo, data)
    if release_filter:
        wanted = set(release_filter)
        available = {release["release"] for release in releases}
        unknown = sorted(wanted - available)
        if unknown:
            raise FixtureError("unknown release(s): {}".format(", ".join(unknown)))
        releases = [release for release in releases if release["release"] in wanted]
    reports = [evaluate_release(repo, release, k_values, threshold) for release in releases]
    return {
        "schema": REPORT_SCHEMA,
        "baseline": BASELINE_NAME,
        "deterministic": True,
        "abstain_threshold": threshold,
        "notes": [
            "Small deterministic lexical (TF-IDF cosine) baseline over Markdown bodies.",
            "Not evidence of semantic retrieval, model quality, answer correctness, or capability filtering.",
            "Sealed scenario and release files are read only; this report is computed outside sealed directories.",
            "Recall@k and MRR use answerable queries only; unsupported-query controls are reported separately.",
        ],
        "releases": reports,
    }


def format_human(report: dict) -> str:
    lines = [
        "Deterministic lexical retrieval baseline (TF-IDF cosine over Markdown bodies)",
        "Limitations: synthetic corpora; lexical only; not semantic retrieval, answer correctness, or model quality.",
        "Abstain threshold (heuristic top-score cut): {:.3f}".format(report["abstain_threshold"]),
        "",
    ]
    for release in report["releases"]:
        recall = " ".join("Recall@{}={:.3f}".format(k, release["recall_at_k"][str(k)]) for k in release["k_values"])
        lines.append("Release: {} ({} documents, scenarios: {})".format(
            release["release"], release["document_count"], ", ".join(release["scenarios"]) or "n/a"
        ))
        lines.append("  Answerable queries: {}".format(release["answerable_count"]))
        lines.append("  {} MRR={:.3f}".format(recall, release["mrr"]))
        lines.append("  Answerable queries below abstain threshold: {}".format(release["answerable_abstained_at_threshold"]))
        for row in release["queries"]:
            status = "HIT" if row["hit_at_k"][str(release["k_values"][0])] else "MISS"
            lines.append(
                "    {} [{}] expected={} top={} top_score={:.4f} abstained={}".format(
                    row["id"],
                    status,
                    ",".join(row["expected_doc_ids"]),
                    ",".join(row["retrieved_doc_ids"]),
                    row["top_score"],
                    row["abstained_at_threshold"],
                )
            )
        lines.append("  Unsupported-query controls (excluded from Recall@k; never counted as answered):")
        for row in release["controls"]:
            lines.append(
                "    {} [{}] top={} top_score={:.4f} abstained={} pointer_docs={} pointer_in_top_k={}".format(
                    row["id"],
                    row["control_type"],
                    ",".join(row["top_doc_ids"]),
                    row["top_score"],
                    row["abstained_at_threshold"],
                    ",".join(row["pointer_doc_ids"]) or "-",
                    ",".join(row["pointer_docs_in_top_k"]) or "-",
                )
            )
        summary = release["control_summary"]
        lines.append(
            "  Controls: {} total, {} below threshold (abstain), {} pointer-doc retrieval(s) not counted as answering".format(
                summary["count"], summary["abstained_at_threshold"], summary["pointer_doc_retrieved_in_top_k"]
            )
        )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--questions",
        default="evaluation/questions.json",
        help="Path to unsealed question fixture (default: evaluation/questions.json)",
    )
    parser.add_argument(
        "--release",
        action="append",
        help="Limit report to this release/tag (repeatable; default: all releases)",
    )
    parser.add_argument(
        "--k",
        nargs="+",
        type=int,
        default=[1, 3, 5],
        help="Recall@k cutoffs (default: 1 3 5)",
    )
    parser.add_argument(
        "--abstain-threshold",
        type=float,
        default=0.20,
        help="Heuristic top-score cutoff reported for unsupported-query abstention (default: 0.20)",
    )
    parser.add_argument("--json", action="store_true", help="Print the full JSON report")
    parser.add_argument("--repo-root", default=".", help="Repository root (default: current directory)")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if any(k < 1 for k in args.k):
        print("error: --k values must be positive integers", file=sys.stderr)
        return 2
    k_values = sorted(set(args.k))
    repo = Path(args.repo_root).resolve()
    questions_path = Path(args.questions)
    if not questions_path.is_absolute():
        questions_path = repo / questions_path
    try:
        data = json.loads(questions_path.read_text(encoding="utf-8"))
        report = build_report(repo, data, args.release, k_values, args.abstain_threshold)
    except (OSError, json.JSONDecodeError, FixtureError) as exc:
        print("error: {}".format(exc), file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True))
    else:
        print(format_human(report), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
