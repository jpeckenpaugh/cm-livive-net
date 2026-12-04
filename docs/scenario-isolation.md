# Scenario Isolation and Concurrency

Rules that let multiple Primary Coordinators run at the same time without
touching each other's work.

## 1. Ownership

Every scenario is a directory under `scenarios/` and has **exactly one**
Coordinator with exclusive write authority.

```
scenarios/<slug>/
  BRIEF.md
  corpus.yml
  staff.yml
  fact-ledger.yaml
  documents/
    markdown/
    pdf/
    README.md
  evaluation/
    MATRIX.md
  reports/
    pagetext/
    lowering-readiness.md
```

- `<slug>` is lowercase and stable: `cafe-marte`, `aurelia-library`, `aurelia-city-hall`.
- No Coordinator writes outside its own directory.
- The Hypervisor verifies each scenario independently.

Artifact ownership is exclusive. `BRIEF.md`, `corpus.yml`, `staff.yml`,
`fact-ledger.yaml`, and `evaluation/MATRIX.md` are Coordinator-authored. The
Hypervisor may inspect and verify them, but must never pre-populate them — not
even as a "proposed" seed. A pre-filled file is a boundary breach.

## 2. Shared, read-only assets

| Asset | Access |
|---|---|
| `rag-data-synthesizer/` (submodule) | read-only for everyone; never modify |
| `docs/aurelia-commons.md` | read-only ground truth; HITL owns changes |
| `AGENTS.md`, `docs/` | read-only for everyone; Human Authority owns changes |
| `.opencode/agents/` | read-only for everyone; Human Authority owns changes |
| `LICENSE` | read-only |

A Coordinator may read the engine docs and other scenarios' **structure** as a
pattern reference. It may never copy facts, names, IDs, or prose from another
scenario. Cross-entity facts come only from `docs/aurelia-commons.md`; a
Coordinator may not invent neighbouring-entity facts or read another scenario's
internal corpus to answer them.

During a concurrent run, a Coordinator may not read a sibling in-progress
scenario's content at all. Structure-only reference applies only to completed
scenarios and the read-only engine. Registry constants a scenario uses are
recorded as derived ledger entries citing the registry ID; no other
cross-scenario fact is duplicated.

## 3. Document IDs and namespaces

Each scenario uses its own stable prefix:

| Scenario | Prefix | Example |
|---|---|---|
| Cafe Marte | `CM-` | `CM-OPS-003` |
| Aurelia Public Library | `PL-` | `PL-OPS-002` |
| Aurelia City Hall | `CH-` | `CH-HR-001` |

IDs are unique within a scenario and never reused across scenarios. Ledger entry
IDs follow the same prefix (`CME-001`, `LBE-001`). Query IDs follow the scenario
(`CM-Q01`).

## 4. Rendering

Render with explicit paths into the scenario's own output directory:

```sh
.venv/bin/python scripts/render_scenario.py \
  --input-dir scenarios/cafe-marte/documents/markdown \
  --output-dir scenarios/cafe-marte/documents/pdf \
  --corpus-yaml scenarios/cafe-marte/corpus.yml \
  --report scenarios/cafe-marte/reports/rendering.json
```

`scripts/render_scenario.py` anchors the engine's permitted output root at this
repository. Add `--brand-yaml` only for an approved brand file; omit
`--illustrations-yaml` when the scenario has no illustrations.

Rules:

- One render invocation per scenario; never point `--output-dir` at another scenario.
- The render report lives under the scenario, not the repo root.
- Do not edit PDFs by hand; edit Markdown and re-render.
- The engine's own venv/requirements are shared read-only; do not install into it
  per scenario.

### Page-text verification

Matrix rows that depend on rendered pages are verified from extracted text:

```sh
.venv/bin/python scripts/extract_pdf_text.py \
  --pdf-dir scenarios/<slug>/documents/pdf \
  --out-dir scenarios/<slug>/reports/pagetext
```

The output is page-marked UTF-8 text under `reports/pagetext/`, outside the PDF
ingestion tree. It is verification evidence, not corpus content.

## 5. Report namespacing

| Report | Owner | Path |
|---|---|---|
| Scenario progress | Coordinator | `scenarios/<slug>/reports/progress.md` |
| Content review | Coordinator / Reviewers | `scenarios/<slug>/reports/content-review.md` |
| Approval record | Coordinator | `scenarios/<slug>/reports/content-approval.md` |
| Rendering provenance | Renderer | `scenarios/<slug>/reports/rendering.json` |
| Rendering re-check | Coordinator | `scenarios/<slug>/reports/rendering-verify.json` |
| Page-marked text | Coordinator | `scenarios/<slug>/reports/pagetext/` |
| Lowering readiness | Coordinator | `scenarios/<slug>/reports/lowering-readiness.md` |
| Hypervisor log | Hypervisor | `reports/hypervisor/<slug>.md` |
| HITL pack (when produced) | Hypervisor | `reports/hypervisor/<slug>-hitl-pack.md` |
| Comparative report | Hypervisor | `reports/hypervisor/<run>-comparative.md` |

The Hypervisor log is outside `scenarios/` so a Coordinator cannot accidentally
overwrite it.

## 6. Concurrency contract

When two or more Coordinators run in parallel:

1. **Separate directories.** Each gets a distinct `scenarios/<slug>/`.
2. **Separate ledgers.** No shared fact ledger; shared facts are duplicated only
   by explicit coordinator decision, never imported.
3. **Separate render targets.** No shared output directories or report files.
4. **No sibling content reads.** A Coordinator may not read a sibling in-progress scenario's content; structure-only reference applies only to completed scenarios and the engine.
5. **Independent verification.** The Hypervisor checks each scenario on its own
   evidence; one passing does not imply the other.
6. **No shared mutable tooling.** If a scenario needs a script change, the
   Authority/HITL owns the change and records it once, outside any scenario.
7. **Ordering.** Coordinators may start simultaneously. If they must share a
   resource, the Hypervisor serialises that resource, not the scenarios.

## 7. Failure handling

- Cross-scenario write detected → revert, mark the round failed, re-run from the
  last clean gate.
- ID collision → reject the artifact; the scenario prefix decides ownership.
- Shared-file edit → restore from the engine's committed state; report the breach.
- Render contamination (one scenario's PDF contains another's facts) → delete the
  output, re-render from source, audit the ledger.

## 8. Checklist before a Coordinator starts

- [ ] `scenarios/<slug>/` exists or is created by the Coordinator alone.
- [ ] Prefix chosen and reserved.
- [ ] No other Coordinator owns the directory.
- [ ] Render paths point inside the scenario.
- [ ] Report namespace is empty or owned.
- [ ] Engine submodule is clean and read-only.
