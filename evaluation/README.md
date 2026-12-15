# Retrieval Baseline Evaluation

This unsealed directory holds a small question fixture for a deterministic
lexical retrieval baseline over the two synthetic sealed releases. It does not
modify any sealed scenario, report, manifest, or tag.

- Fixture: `evaluation/questions.json` (schema `retrieval-baseline-questions/v1`)
- Baseline: `scripts/retrieval_baseline.py` (Python stdlib only)
- Tests: `tests/test_retrieval_baseline.py`

## Fixture shape

Each release entry names its sealed manifest and scenarios. Queries are either:

- **Answerable:** `expected_doc_ids` lists the document IDs that support the
  answer (for example `CM-STF-001` for the base refill rule). Recall@k and MRR
  count a hit when any expected ID appears in the top-k retrieved documents.
- **Unanswerable control:** `unanswerable: true`, an empty `expected_doc_ids`,
  `control_type` of `intentional_unknown` or `out_of_domain`, and optional
  `pointer_doc_ids` for a document that cites missing evidence (for example
  `CM-OPS-002` citing `CAL-4126`) or states that a decision is not established.
  Controls are excluded from Recall@k and MRR. A retrieved document, including a
  pointer document, is never counted as answering a control.

Questions are adapted from the sealed `scenarios/*/evaluation/MATRIX.md` files;
document IDs come from the manifest Markdown paths. The synthetic/fictional
nature of both corpora is unchanged.

## Baseline method

`scripts/retrieval_baseline.py` reads only the Markdown bodies listed in each
release manifest, strips YAML front matter, lowercases tokens, removes a small
fixed stopword list, and ranks documents by TF-IDF cosine similarity. Ranking
ties are broken by ascending document ID. There is no network, model, embedding,
capability filter, or randomness, so repeated runs are byte-identical.

Run it from the repository root:

```sh
uv run python scripts/retrieval_baseline.py --questions evaluation/questions.json --k 1 3 5
uv run python scripts/retrieval_baseline.py --questions evaluation/questions.json --release cafe-marte-v1 --k 1 3 5 --json
```

Options: `--questions`, `--release` (repeatable), `--k`, `--abstain-threshold`
(default `0.20`, a simple reported heuristic over the top score), `--json`, and
`--repo-root`.

## Current baseline results (default threshold 0.20)

| Release | Documents | Answerable | Controls | Recall@1 | Recall@3 | Recall@5 | MRR |
|---|---:|---:|---:|---:|---:|---:|---:|
| `cafe-marte-v1` | 10 | 7 | 3 | 0.714 (5/7) | 1.000 | 1.000 | 0.857 |
| `aurelia-civic-v1` | 24 | 13 | 5 | 0.769 (10/13) | 1.000 | 1.000 | 0.885 |

Per-release misses at rank 1 are lexical ambiguity, not answer errors: the base
refill question retrieves the ops amendment first (`CM-OPS-001` before
`CM-STF-001`), the festival-hours question retrieves the promotional menu board
first (`CM-PUB-001` before `CM-PUB-002`), and in the combined civic release the
shared term "pay band" ranks `CH-HR-001` above `PL-HR-001`.

### Unsupported-query behavior

At the default heuristic threshold of `0.20`:

- **`cafe-marte-v1` (3 controls):** 1 of 3 is below threshold (`CM-Q12` weather,
  out of domain). The two intentional-unknown controls (`CM-Q06` calibration
  value, `CM-Q11` quiet hour) score above threshold because the corpus contains
  pointer documents (`CM-OPS-002`, `CM-PUB-002`) with overlapping vocabulary;
  those pointer documents are recorded as retrieved but **not** counted as
  answers.
- **`aurelia-civic-v1` (5 controls):** 3 of 5 are below threshold (`PL-Q17` and
  `CH-Q16` out of domain, `CH-Q19` unresolved escalation decision). Pointer-doc
  retrieval occurs in top-k for `PL-Q07` (`PL-OPS-002`), `CH-Q15` (`CH-OPS-002`),
  and `CH-Q19` (`CH-OPS-001`); none is counted as answering.

The threshold is not calibrated and is reported only to show behavior; controls
with pointer documents are a lexical trap because the missing-evidence document
is the right source to retrieve for abstention, not a source of an answer. The
same threshold also marks 2 of 7 Café Marte answerable queries and 7 of 13 civic
answerable queries below threshold, so a low top score is not a solved
abstention signal.

## Limits

- Synthetic, fictional corpora only; no real-world facts or model generations.
- Lexical TF-IDF baseline only: it does not measure semantic retrieval, answer
  correctness, capability/access filtering, hallucination, or model quality.
- Matrix queries are capability-relative; this baseline is capability-agnostic
  and indexes all Markdown documents in a release together (both civic scenarios
  share one index for `aurelia-civic-v1`).
- The sealed files are read-only inputs; no sealed path is modified by this
  evaluation.
