# Supervised Corpus Synthesis

An experiment in **top-down multi-agent corpus generation**. A single Hypervisor
supervises one or more Primary Coordinators, each owning one scenario, and each
Coordinator instantiates bounded Authors and independent Reviewers to build
fictional document corpora for RAG testing.

The first scenario is **Cafe Marte** — a fictional cafe on Mars. It is deliberately
non-Earth (fictional settlement, fake currency, invented organisations) so that
pretrained models cannot answer from memory and every answer must come from the
corpus.

This repository is the **host**. The reusable authoring and rendering engine lives
in the `rag-data-synthesizer/` git submodule and is treated as **read-only**.
Scenario content lives under `scenarios/<slug>/` and belongs to exactly one
Coordinator.

## Topology

```
You (Authority)
 │
 ▼
Hypervisor
 │   instantiates, orients, adjudicates, verifies, relays
 ▼
Primary Coordinator(s)
 │   each owns one scenario: plan, ledger, stages, integration, approval
 ├──────────────┬──────────────┐
 ▼              ▼              ▼
Author(s)    Reviewer(s)    Author(s)
```

Only the Hypervisor spawns Coordinators. Only a Coordinator spawns Authors and
Reviewers. Authors and Reviewers are leaves: they never spawn and never
communicate sideways. Concurrent runs are supported: one Coordinator per scenario,
with separate directories, ledgers, reports, and render targets.

## The protocol in one paragraph

Every agent runs the same two-phase handshake. On launch it receives an
**assignment envelope**, enters a read-only **interrogation** phase, and reports
its understanding plus any blocking questions. Its parent **adjudicates** those
questions (escalating material ones to the level above) and returns a
**resolution envelope**. The same child session then executes its bounded work
and returns a **completion report**. Routine fictional decisions are resolved at
the lowest competent level; only material decisions travel up.

The **top seat is the exception**. The primary Hypervisor has no parent agent, so
it returns an `orientation_report` instead of an `interrogation_report`: scope,
constraints, acceptance criteria, role-boundary notes, delegated artifacts, and
blocking questions. It does not draft the Coordinator's deliverables. "Frame,
don't fill."

## Repository layout

```
README.md                       this file
AGENTS.md                       binding rules loaded by every agent
docs/
  hypervisor-protocol.md        state machine, envelopes, gates, failure modes
  scenario-isolation.md         one-scenario-per-coordinator and concurrency rules
  aurelia-commons.md            HITL-owned shared geography registry
.opencode/
  opencode.json                 project config (subagent depth)
  agents/
    hypervisor.md               top seat: frames scope, spawns Coordinators, verifies, proposes rules
    coordinator.md              one scenario: plan, ledger, stages, integration
    author.md                   bounded Markdown author
    reviewer.md                 read-only independent reviewer
    superdo.md                  break-glass only; not used in supervised runs
scripts/
  render_scenario.py            repo-root render wrapper (anchors engine output root)
  extract_pdf_text.py           read-only page-text extraction for matrix verification
  release_seal.py               nested Merkle seal and verifier
releases/
  <tag>/
    manifest.json               per-file lengths and hashes, group roots, corpus root, seal
    SEAL.txt                    human-readable gold stamp
todo/hypervisor/                run orders for the Hypervisor
rag-data-synthesizer/           read-only engine (git submodule)
scenarios/
  <slug>/                       one Coordinator's exclusive workspace
    BRIEF.md
    corpus.yml
    staff.yml
    fact-ledger.yaml
    documents/
      markdown/
      pdf/
      README.md                 generated document index
    evaluation/MATRIX.md
    reports/
      pagetext/                 page-marked text for matrix verification
      lowering-readiness.md
```

## What a run produces

For each scenario: a brief, staff registry, corpus plan, fact ledger, approved
Markdown sources, rendered PDFs, a document index, a rendering provenance report,
and a `(Query × Capability)` golden matrix. The matrix is human-authored during
corpus validation and later frozen as integer golden vectors for a deterministic
appliance.

Where the brief requires it, a run also produces a public comment board, a
moderation/consent/quarantine log, a non-capability ownership view, page-marked
text for matrix verification, a lowering-readiness note, and — for concurrent
runs — a comparative report.

A released version is also sealed — see below.

## Release sealing

A released corpus is sealed with a nested Merkle manifest. Every file contributes
a leaf of `path + NUL + byte_length + NUL + sha256`; every directory group
contributes a Merkle root; the corpus contributes a Merkle root; and the canonical
manifest body is sealed with a top-level SHA-256. The annotated git tag carries the
seal, so the chain is:

```
file bytes → file leaves → group roots → corpus Merkle root → manifest seal → annotated tag
```

This is a tamper-evident content seal, not an identity signature. Add a GPG or SSH
signature to the tag if authorship must be proven. The seal covers the Cafe Marte
release only; later docs, scripts, and TODO 02 changes do not alter it, and
`verify` should still pass.

Current seals: **`cafe-marte-v1`** (42 files, 561,229 bytes) and
**`aurelia-civic-v1`** (98 files, 1,615,109 bytes).

- Manifest: `releases/cafe-marte-v1/manifest.json`
- Merkle root: `6d3f8061e6a1429600d029bbdafd525801b680080abc69d8963b44c5d9f7a32d`
- Seal: `7e971bf781adc65bcf3d00cc14e7c3bbcfd68639d5a9d666968f3c339f08f248`
- Source commit: `2cca8792e8a06e6edf0aa43f1bb8a3ea13c8b970`

**Civic seal:** **`aurelia-civic-v1`**, 98 files, 1,615,109 bytes.

- Manifest: `releases/aurelia-civic-v1/manifest.json`
- Merkle root: `51ee19b216cf16da55b143de2378e5c9172c00bac2118b233cd0cf88b7256209`
- Seal: `63090c4482daecaaeef762bfad17e2ca6db2dc313e27fba460a0039bd932e7a1`
- Source commit: `58f7cfc25e315ef0d10b549b45484ebf1ab93f31`

**Known v1 notes for the civic release:** the Library governance document
reproduces the evaluation legend in `PL-ADM-001` §3.7 (M-06), accepted as a v1
defect with cleanup before appliance lowering; the fiction notices and page
footer are accepted as a D-010 carry-over.

Verify at any time (both original seals must keep passing):

```sh
python3 scripts/release_seal.py verify releases/cafe-marte-v1/manifest.json
python3 scripts/release_seal.py verify releases/aurelia-civic-v1/manifest.json
```

For the pinned `rag-data-synthesizer` revision, the end-to-end trace of
`CM-OPS-002` from inputs through role outputs to the sealed files, and the
verification/tamper rules, see [release trace](release-trace.md).

Seal a future release:

```sh
python3 scripts/release_seal.py seal --corpus <slug> --version v1 --tag <tag>
git add releases/<tag>
git commit -m "Seal <slug> <version>"
git tag -a <tag> -m "sealed: <merkle_root>"
```

## Ground rules

The complete rules are in [`AGENTS.md`](AGENTS.md). In short:

- Interrogate before executing; the first phase is read-only.
- Never communicate sideways; all questions go to your parent.
- Stay inside your assignment's scope and your scenario directory.
- Authors do not approve; Reviewers do not edit; Coordinators do not write prose;
  the Hypervisor does none of the work.
- **Frame, don't fill.** The Hypervisor defines form, acceptance, and gates; the
  Coordinator owns the brief, plan, staff, ledger, inventory, and matrix.
- The ledger governs. Never invent a fact; intentional unknowns stay unknown.
- **No external grounding below the Hypervisor.** No web search, web fetch,
  browser, MCP, or outside source. Every scenario fact is invented by the model
  and recorded in the ledger; the Hypervisor may use web tools for tooling
  questions only.
- The engine submodule and `LICENSE` are read-only.
- Fiction only. No real people, businesses, or data.

## Current status

- Engine submodule: added and read-only.
- Seat profiles: `hypervisor`, `coordinator`, `author`, `reviewer` defined with
  hard permission boundaries; `superdo` retained as break-glass only.
- Depth probe: passed (`subagent_depth: 3`).
- **Cafe Marte v1:** released and sealed. 10 sources, 10 PDFs (39 pages), 65-cell
  matrix (60 page-verified), G0–G6 passed on evidence. Tag `cafe-marte-v1`; seal
  `7e971bf781adc65bcf3d00cc14e7c3bbcfd68639d5a9d666968f3c339f08f248`.
- **Todo 02:** complete and committed at `1851b2d`. Aurelia Public Library and
  Aurelia City Hall, 12 sources and 12 PDFs each (57 + 47 pages), both G6,
  isolation and copied-fact scan passed. Comparative result: **GO for scale-out,
  NO-GO for appliance lowering**. Tag `aurelia-civic-v1`; seal
  `63090c4482daecaaeef762bfad17e2ca6db2dc313e27fba460a0039bd932e7a1`.
- **Pre-lowering items:** M-06 evaluation legend in `PL-ADM-001` §3.7; boilerplate
  similarity (139 shared 8-grams vs Cafe Marte); four intentional unknowns remain
  unanswered.
- **Release trace and retrieval baseline:** `docs/release-trace.md` records the
  engine pin `2f66cd9` and the sealed trace; `evaluation/questions.json` and
  `scripts/retrieval_baseline.py` provide a small deterministic lexical baseline
  outside sealed directories (see `evaluation/README.md`). It reports Recall@k and
  unsupported-query controls separately for synthetic corpora; it is not model,
  semantic, or answer-quality evidence.

## Documentation

- [AGENTS.md](AGENTS.md) — binding rules for all agents.
- [docs/release-trace.md](release-trace.md) — pinned engine revision, scenario trace, seal checks.
- [evaluation/README.md](../evaluation/README.md) — unsealed retrieval baseline fixture and results.
- [docs/hypervisor-protocol.md](docs/hypervisor-protocol.md) — protocol detail.
- [docs/scenario-isolation.md](docs/scenario-isolation.md) — isolation and concurrency.
- [docs/aurelia-commons.md](docs/aurelia-commons.md) — HITL-owned shared geography.
- [todo/hypervisor/02-two-scenarios.md](todo/hypervisor/02-two-scenarios.md) — Todo 02 run order and result.
- [reports/hypervisor/todo-02-comparative.md](reports/hypervisor/todo-02-comparative.md) — Library/City Hall comparison.
- [releases/cafe-marte-v1/SEAL.txt](releases/cafe-marte-v1/SEAL.txt) — Cafe Marte seal.
- [releases/aurelia-civic-v1/SEAL.txt](releases/aurelia-civic-v1/SEAL.txt) — civic corpora seal.
- `scripts/release_seal.py` — nested Merkle seal and verifier.
- `scripts/extract_pdf_text.py` — page-text extraction for matrix verification.
- `scripts/retrieval_baseline.py` — deterministic lexical retrieval baseline (stdlib only).
- `rag-data-synthesizer/docs/corpus-generation-workflow.md` — the upstream
  authoring workflow this experiment supervises.
