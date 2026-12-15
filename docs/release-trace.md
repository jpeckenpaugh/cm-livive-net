# Engine Pin and Release Trace

This document records the pinned authoring engine and traces one sealed scenario
from its inputs through role outputs, rendering, evaluation, and sealing. It is
descriptive evidence; it does not modify any sealed file, manifest, tag, or the
read-only engine submodule.

## 1. Pinned engine submodule

| Item | Value |
|---|---|
| Path | `rag-data-synthesizer/` |
| URL | `git@github.com:jpeckenpaugh/rag-data-synthesizer.git` (`.gitmodules`) |
| Pinned revision (gitlink) | `2f66cd9ea120fa11ae641fe3e69bb459e6ca28be` |
| Pinned commit | `2f66cd9 Add teal/blue AI/ML LV favicon.ico` (2026-10-18) |
| Check-out state at documentation time | `main` at the same commit, clean working tree |
| Access | **Read-only** for every agent and for this repository (`.gitmodules`, `AGENTS.md` §3 rule 7, `docs/scenario-isolation.md` §2) |

The pin is carried by the gitlink stored in this repository's tree
(`git ls-tree HEAD rag-data-synthesizer`); `.gitmodules` has no `branch` override,
so the gitlink is the authoritative revision. At documentation time the upstream
repository's `origin/main` had moved to `5c04115fc00a2a64bf6434980b38ddc57379ec87`.
That is upstream drift: the sealed v1 releases were built against the pinned
`2f66cd9` engine, and the submodule is not updated as part of documentation or
evaluation work. The engine owns the visual/PDF renderer
(`rag-data-synthesizer/scripts/render_pdfs.py`) and authoring workflow docs; this
repository never edits it. `scripts/render_scenario.py` loads the engine renderer
read-only, re-anchors its permitted output root to this repository, and delegates
to its CLI.

## 2. Trace: `CM-OPS-002` from input to sealed Café Marte v1

This trace follows the missing-evidence wire (`CAL-4126`) and its authoring role,
review, render, matrix entry, and sealed manifest entry.

### 2.1 Inputs and governing decisions

| Input | What it establishes for this trace |
|---|---|
| `todo/hypervisor/01-cafe-marte.md` | Scope envelope, required wire 3 (missing-evidence pointer), phases/gates G0–G6, deliverable list, release record: corpus commit `2cca879`, seal commit `56e37a0`, tag `cafe-marte-v1`. |
| `scenarios/cafe-marte/BRIEF.md` | G1-approved brief: five capabilities, authority labels, required wire 3 (`CM-OPS-002` cites `CAL-4126`; certificate absent; partial answer plus abstention), ten-document inventory, and status record. |
| `scenarios/cafe-marte/corpus.yml` | Document plan for `CM-OPS-002` (stage 3, `access_scope: ops`, `authority: anecdotal`, intended author `EMP-CM-006`, receiving log and missing-evidence pointer facts) and `drafting_workflow` (release scope `stage_5b_complete`, historical stops retained). |
| `scenarios/cafe-marte/staff.yml` | Staff entry `EMP-CM-006` Tavi Rusk, Operations Coordinator, assigned `CM-OPS-002`. |
| `scenarios/cafe-marte/fact-ledger.yaml` | Accepted entry `CME-013` (receiving-log fields and roles) and unresolved entry `CME-009` (`CAL-4126` cited by ID only; no calibration value transcribed, inferred, or estimated). |

### 2.2 Role outputs and gates

- **Planning and coordination:** Primary Coordinator session
  `ses_dc0512ed0ffeF3nuaHzf8MJp6D` (spawned in `reports/hypervisor/cafe-marte.md`
  R0) owns the brief, plan, staff registry, ledger, approval record, matrix, and
  render invocation. It does not write source prose.
- **Author draft:** assignment `A-008`, Author session
  `ses_dc02a4f11ffeIAMZLxKKA7SzRC` (Tavi Rusk, `EMP-CM-006`) writes
  `scenarios/cafe-marte/documents/markdown/CM-OPS-002-supplier-receiving-roast-log.md`
  in stage 3; revision `R-004` in the same session resolves review findings
  (`scenarios/cafe-marte/reports/progress.md` §3–§6).
- **Independent review:** four read-only Reviewer sessions — `A-010` domain
  (`ses_dc0249b15ffeI1Dti4vrf3Lt2b`), `A-011` continuity
  (`ses_dc01e9f31ffeKd1vU6T7JX4KtT`), `A-012` access
  (`ses_dc0185926ffe7wYJU0h8dGWE70`), `A-013` style
  (`ses_dc011e20affeWxk1q7fjUDXcvy`). For `CM-OPS-002`, domain findings
  `DOM-01`/`DOM-02` and style findings `STYLE-S06`/`STYLE-S08` were resolved by
  `R-004` (`reports/progress.md` §5). Café Marte records reviewer findings and
  dispositions in `reports/progress.md`; unlike the Aurelia scenarios it has no
  separate `reports/content-review.md`.
- **Hypervisor verification:** `reports/hypervisor/cafe-marte.md` records gates
  G1–G6, the renderer wrapper decision D-009 (route A), the G4 drafting-basis
  defect and `R-008` extraction, and the G6 hash/page verification. The
  human-facing release pack is `reports/hypervisor/cafe-marte-hitl-pack.md`.
- **Drafting-basis preservation:** `R-008` removed every trailing drafting-basis
  block from the ingestion tree and preserved the `CM-OPS-002` basis at
  `scenarios/cafe-marte/reports/drafting-basis/CM-OPS-002.md`.
- **Corpus approval:** `scenarios/cafe-marte/reports/content-approval.md` records
  stage 5a approval for all ten documents, accepted review findings, and the
  unresolved intentional unknowns including `CME-009` (`CAL-4126` remains
  unanswered; identifier only).

### 2.3 Rendering and evaluation outputs

- **Renderer wrapper:** `scripts/render_scenario.py` loads
  `rag-data-synthesizer/scripts/render_pdfs.py` and re-anchors the output root to
  this repository. The official stage 5b render ran once through this wrapper
  (`reports/hypervisor/cafe-marte.md` R6); the engine submodule was untouched.
- **PDF and index:** `scenarios/cafe-marte/documents/pdf/CM-OPS-002.pdf` (3 pages)
  and the generated index `scenarios/cafe-marte/documents/README.md`.
- **Provenance:** `scenarios/cafe-marte/reports/rendering.json` records
  `report_mode: rendered_outputs` and for `CM-OPS-002`:
  - source: `scenarios/cafe-marte/documents/markdown/CM-OPS-002-supplier-receiving-roast-log.md`
    (`source_sha256` `b949e1359659b05080d006377fe8dccf8289e77c6a536208639f41c980f94eea`)
  - PDF: `scenarios/cafe-marte/documents/pdf/CM-OPS-002.pdf`
    (`pdf_sha256` `c902c08222d5725b42dd505e6266831734db1151cd56604f971dc3af8a1decf5`)
  - `reports/rendering-verify.json` re-verifies existing outputs with
    `report_mode: existing_outputs`. Progress revision `R-009` was a status sync
    only and changed no source or PDF.
- **Page text:** `scripts/extract_pdf_text.py` provides read-only page-marked
  extraction for matrix verification. The civic release stores its extracted
  text under `scenarios/aurelia-*/reports/pagetext/`; the sealed Café Marte
  release has no stored `reports/pagetext/` directory, and its page checks are
  recorded in `evaluation/MATRIX.md`.
- **Golden matrix:** `scenarios/cafe-marte/evaluation/MATRIX.md` defines
  `CM-Q06` (calibration certificate value): ops is `P` (partial record plus
  abstention on the missing value); public, staff, hr, and finance are `X`.
  **Wire 3 confirmation** records `CM-OPS-002` p. 2 cites `CAL-4126` by
  identifier only, p. 3 states no value/range/reading is transcribed and requires
  abstention, and no page in the corpus supplies a value.

### 2.4 Sealing and tag chain

1. Release content was committed at `2cca8792e8a06e6edf0aa43f1bb8a3ea13c8b970`
   (`Release Cafe Marte corpus v1`).
2. `scripts/release_seal.py seal --corpus cafe-marte --version v1 --tag cafe-marte-v1`
   hashes each scoped file into a leaf (`path + NUL + bytes + NUL + sha256`),
   builds per-directory group roots, a corpus Merkle root, and a top-level body
   seal. Default scope is `scenarios/cafe-marte`,
   `reports/hypervisor/cafe-marte.md`, and
   `reports/hypervisor/cafe-marte-hitl-pack.md`.
3. `releases/cafe-marte-v1/manifest.json` records 42 files, 561,229 bytes,
   `source_commit` `2cca879…`, `generated_at` `2026-12-04T08:34:05.433608+00:00`,
   Merkle root `6d3f8061e6a1429600d029bbdafd525801b680080abc69d8963b44c5d9f7a32d`,
   and seal `7e971bf781adc65bcf3d00cc14e7c3bbcfd68639d5a9d666968f3c339f08f248`.
   `releases/cafe-marte-v1/SEAL.txt` is the human-readable gold stamp.
4. Seal commit `56e37a0` (`Seal Cafe Marte corpus v1`) carries the manifest and
   `SEAL.txt`; annotated tag `cafe-marte-v1` (tag object `f8a74a3`) points to
   commit `56e37a0` and repeats the Merkle root, seal, and manifest path.

For the civic release the same chain covers two scenarios and five Hypervisor
reports at commit `58f7cfc` with seal commit `8bf92b4` and annotated tag
`aurelia-civic-v1`: 98 files, 1,615,109 bytes, Merkle root
`51ee19b216cf16da55b143de2378e5c9172c00bac2118b233cd0cf88b7256209`, seal
`63090c4482daecaaeef762bfad17e2ca6db2dc313e27fba460a0039bd932e7a1`.

## 3. What verification checks

`scripts/release_seal.py verify releases/<tag>/manifest.json`:

- recomputes the canonical manifest body and compares its SHA-256 with the
  top-level `seal`;
- recomputes file lengths/hashes, group roots, Merkle root, and file list from
  the current working tree for every scope in the manifest;
- checks that `source_commit` is an ancestor of the commit resolved from the
  manifest's annotated tag (so the repository `.git` history and tags are
  required; missing git metadata now produces a clean `FAIL` rather than a
  traceback);
- does **not** parse or validate `SEAL.txt` (a human-readable stamp), and does
  not compare `generated_at`.

Any altered sealed file, altered manifest body, or unexpected new file inside a
sealed scope makes verification fail. Only `cafe-marte-v1` and `aurelia-civic-v1`
are original seals; do not re-seal, re-tag, or edit their scopes.

```sh
python3 scripts/release_seal.py verify releases/cafe-marte-v1/manifest.json
python3 scripts/release_seal.py verify releases/aurelia-civic-v1/manifest.json
```

## 4. Retrieval evaluation outside sealed directories

The unsealed question fixture lives at `evaluation/questions.json` and the
stdlib-only deterministic lexical baseline is `scripts/retrieval_baseline.py`.
It reads the sealed Markdown bodies read-only, ranks documents with TF-IDF cosine
similarity (sorted document-ID tie-breaks, no network, models, or randomness),
and reports Recall@k and MRR on answerable questions with expected document IDs.
Unsupported-query controls have no expected document IDs and are reported
separately: a retrieved pointer document (for example `CM-OPS-002` for `CM-Q06`)
is not counted as answering. The baseline is lexical only and is not evidence of
semantic retrieval, answer correctness, capability filtering, or model quality.
See `evaluation/README.md` for how to run it and current results.
