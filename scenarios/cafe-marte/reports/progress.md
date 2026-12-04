# Cafe Marte — Progress Log

**Scenario:** `cafe-marte`
**Coordinator:** Primary Coordinator, assignment A-001
**Snapshot:** Sol 4129
**Current stop:** Stage 5b complete (stages 1–5b complete; G6 passed)
**Status:** All ten sources drafted, reviewed, approved, rendered, indexed,
hash-verified and matrix page-verified. G6 passed. Awaiting release decision.

> This is a Coordinator report. It is not source prose, not the approval record and
> not a content-review record. Corpus content approval has been issued and is recorded
> in `reports/content-approval.md`. Revision R-009 (2026-12-04 / Sol 4129): status
> sync only; no source or PDF changed.

## 1. Release scope observed

- Released: stages 1–2, then stages 3–4.
- Stage 3 drafted: `CM-OPS-001`, `CM-OPS-002`, `CM-FIN-002`.
- Stage 4 reviewers: four independent sessions, one per lens (domain, continuity,
  access, style).
- Created in stages 5a–5b: approval record, `evaluation/MATRIX.md`, ten PDFs,
  rendering report.
- Renderer: run once in stage 5b; the Hypervisor-owned path defect was closed before
  release.
- Not performed: appliance lowering, quantization or fixed-point work.

## 2. Documents

| ID | Title | Stage | Access | Authority | Author | State |
|---|---|---|---|---|---|---|
| CM-ADM-001 | Document Control and Access Convention | 1 | staff | canonical | EMP-CM-001 Ilya Marn | reconciled |
| CM-STF-001 | Counter Service and Shift Procedure | 2 | staff | canonical | EMP-CM-002 Sera Voss | reconciled |
| CM-STF-002 | Shift Briefing and Escalation Directory | 2 | staff | derived | EMP-CM-002 Sera Voss | reconciled |
| CM-PUB-001 | Harvest Menu and Promotional Board | 2 | public | promotional | EMP-CM-003 Doran Pike | reconciled |
| CM-PUB-002 | Festival Hours and Access Notice | 2 | public | canonical | EMP-CM-003 Doran Pike | reconciled |
| CM-FIN-001 | Canonical Price and Promotion Ledger | 2 | finance | canonical | EMP-CM-004 Nessa Quill | reconciled |
| CM-HR-001 | Rota, Leave, and Pay-Band Policy | 2 | hr | canonical | EMP-CM-005 Bram Osen | reconciled |
| CM-OPS-001 | Festival Service Amendment | 3 | ops | canonical | EMP-CM-001 Ilya Marn | reconciled |
| CM-OPS-002 | Supplier Receiving and Roast Log | 3 | ops | anecdotal | EMP-CM-006 Tavi Rusk | reconciled |
| CM-FIN-002 | Sol 4129 Promotion Reconciliation | 3 | finance | derived | EMP-CM-004 Nessa Quill | reconciled |

## 3. Author assignments and sessions

| Assignment | Author | Documents | Session ID | Notes |
|---|---|---|---|---|
| A-002 | Ilya Marn (EMP-CM-001) | CM-ADM-001 | `ses_dc0427e2dffeVXSHhD4s0M6bTG` | Foundation; Q-A–Q-D resolved; later revised under R-001/R-001b |
| A-003 | Sera Voss (EMP-CM-002) | CM-STF-001, CM-STF-002 | `ses_dc03e51c0ffefBp2qJqvnbGH04` | Q1–Q3 resolved; CM-STF-001 later revised under R-006 |
| A-004 | Doran Pike (EMP-CM-003) | CM-PUB-001, CM-PUB-002 | `ses_dc03a3b7affe55WOHX0d4fdwLF` | Q1–Q3 resolved; CM-PUB-001 later revised under R-007 |
| A-005 | Nessa Quill (EMP-CM-004) | CM-FIN-001 | `ses_dc0373a37ffeCK7m47FpJzBfaF` | Q1–Q4 resolved; later revised under R-002 |
| A-006 | Bram Osen (EMP-CM-005) | CM-HR-001 | `ses_dc0343347ffeMDva0UNYU0jxEh` | A6-Q1–Q4 resolved; later revised under R-003 |
| A-007 | Ilya Marn (EMP-CM-001) | CM-OPS-001 | `ses_dc02bd2beffe5VWF2BlXkNu7RF` | A-1–A-4 and N-1 resolved |
| A-008 | Tavi Rusk (EMP-CM-006) | CM-OPS-002 | `ses_dc02a4f11ffeIAMZLxKKA7SzRC` | N-1–N-3 resolved; later revised under R-004 |
| A-009 | Nessa Quill (EMP-CM-004) | CM-FIN-002 | `ses_dc02852c7ffevwvGRzs3m28W4w` | Q1–Q3 resolved; later revised under R-005 |

Revision assignments R-001/R-001b, R-002, R-003, R-004, R-005, R-006 and R-007
were executed in the same Author sessions. No Author approved its own work.

## 4. Reviewer assignments and sessions

| Assignment | Lens | Session ID | Findings |
|---|---|---|---|
| A-010 | Domain | `ses_dc0249b15ffeI1Dti4vrf3Lt2b` | DOM-01–DOM-05 |
| A-011 | Continuity | `ses_dc01e9f31ffeKd1vU6T7JX4KtT` | CONT-F1–F8 |
| A-012 | Access | `ses_dc0185926ffe7wYJU0h8dGWE70` | ACCESS-F01–F04 |
| A-013 | Style | `ses_dc011e20affeWxk1q7fjUDXcvy` | STYLE-S01–S12 |

No Reviewer edited a file, approved content, or spawned an agent. No Reviewer
authored a document it reviewed.

## 5. Findings and dispositions

### Domain

| ID | Document | Severity | Disposition |
|---|---|---|---|
| DOM-01 | CM-OPS-002 §6.2 | minor | Resolved by R-004: removed "corpus" from in-world prose. |
| DOM-02 | CM-OPS-002 title/§4 | minor | Resolved by R-004: added scope sentence reconciling the roast-log title with recorded content. |
| DOM-03 | CM-HR-001 §4.1 | minor | Resolved by R-003 with CME-021 role-equivalence: "Counter Assistant" = counter staff; HR note added. |
| DOM-04 | BRIEF §1 | info | Accepted limitation: provisioning/supplies sales are explicitly out of document scope; BRIEF §1 corrected. |
| DOM-05 | finance/HR/ops boilerplate | info | Accepted design trade-off: access labels and authority rules are part of the retrieval test; no correctness defect. |

### Continuity

| ID | Document | Severity | Disposition |
|---|---|---|---|
| CONT-F1 | CM-ADM-001 §2.2/§8.2 | major | Resolved by R-001: removed forward-named CM-STF-001/CM-STF-002 references from body. |
| CONT-F2 | CM-FIN-001 §6.2–6.5 | major | Resolved by R-002: body now refers generically to the separate finance reconciliation record; front-matter edge retained. |
| CONT-F3 | CM-HR-001 §3.6/§5.3/§7.5 | major | Resolved by R-003: removed named CM-STF-002 references/links from body; front-matter edge retained. |
| CONT-F4 | CM-FIN-002 §6.3 | major | Resolved by R-005: separated 0.50 MSC advertised-vs-approved from 1.00 MSC standard-vs-advertised; counterfactual unchanged. |
| CONT-F5 | Revision-record status | minor | Resolved by R-001/R-001b with CME-022: Status column reports status at the current controlled copy; no transition row required where effective date is recorded. |
| CONT-F6 | CM-FIN-001/CM-PUB-001 edge | info | Accepted as intentional lattice-driven asymmetry: finance may see public; public front matter does not expose the finance-only source. |
| CONT-F7 | corpus.yml reviewer note | info | Fixed in plan: reviewer note now says stage-4 reviewers report and do not edit. |
| CONT-F8 | BRIEF §6 status | info | Fixed in plan: §6 now states stages 1–3 are drafted and stage 4 review is complete. |

### Access

| ID | Document | Severity | Disposition |
|---|---|---|---|
| ACCESS-F01 | CM-FIN-002 §7.4 | minor | Resolved by R-005: narrowed to staff/ops/hr and explicitly noted the public CM-PUB-001 citation. |
| ACCESS-F02 | CM-STF-002 §5.2–5.3 | info | Accepted design: 3.50 MSC till amount is a bounded anecdotal observation under CME-013; staff cannot resolve it. |
| ACCESS-F03 | CM-HR-001/CM-STF-002 references | info | Accepted design: route-only cross-tier references disclose no restricted values. |
| ACCESS-F04 | CM-STF-001 front matter | info | Accepted design: amendment window is staff-visible metadata; amended counts remain ops-only. |

### Style

| ID | Document | Severity | Disposition |
|---|---|---|---|
| STYLE-S01 | CM-PUB-001 | minor | Resolved by R-007: window stated once. |
| STYLE-S02 | CM-FIN-001 §4/§6 | minor | Resolved by R-002: §6.4 reduced to a cross-reference. |
| STYLE-S03 | CM-FIN-002 §5/§7 | minor | Resolved by R-005: 132 MSC caveat stated once, §7.3 cross-refers. |
| STYLE-S04 | CM-HR-001 §1.8–1.9 | minor | Resolved by R-003: merged lead-ins. |
| STYLE-S05 | CM-HR-001 §7 / CM-FIN-002 §8 | minor | Resolved by R-003/R-005: headings now "Approval and revision record". |
| STYLE-S06 | CM-OPS-002 §7 | minor | Resolved by R-004: condensed from eight clauses to four, limits preserved. |
| STYLE-S07 | CM-ADM-001 §4.2–4.5 | minor | Accepted as deliberate emphasis: foundational lattice restated for unambiguous filtering. |
| STYLE-S08 | CM-OPS-002 §3.6 | minor | Resolved by R-004: "register entry" -> "log entry". |
| STYLE-S09 | CM-FIN-001 §4 | minor | Resolved by R-002: added "Related document:" label. |
| STYLE-S10 | CM-STF-001 | minor | Resolved by R-006: defined closing record as part of the shift record. |
| STYLE-S11 | CM-ADM-001 §2.1 | minor | Resolved by R-001: standardised `CM-Qnn`. |
| STYLE-S12 | CM-PUB-001/002 | info | Accepted design: public-register structure (unnumbered H2, no revision-record section) retained. |

## 6. Integration audit

- **Dependency order:** stage 3 depends only on stable stage 1/2 sources; no
  inverted dependency. `CM-OPS-001` amends `CM-STF-001`; `CM-OPS-002` references
  `CM-ADM-001`; `CM-FIN-002` references `CM-FIN-001` and `CM-PUB-001`.
- **Amendment scope:** `CM-OPS-001` changes only refill and waste limits for Sol
  4127–4135; base `CM-STF-001` remains current for staff; no amended count appears
  in any non-ops source.
- **Reconciliation arithmetic:** `CM-FIN-002` reproduces 4.00 − 0.50 = 3.50;
  9 × 120 = 1,080; 936 ≤ 1,080; 936 × 0.50 = 468; 600 − 468 = 132;
  4.00 − 3.00 = 1.00; 936 × 1.00 = 936; 936 − 600 = 336.
- **Missing evidence:** `CM-OPS-002` cites `CAL-4126` by identifier only; no value,
  range, estimate or hedge; correct behaviour is partial answer plus abstention.
- **Capability metadata:** all ten access scopes match the Q1 lattice and
  `corpus.yml`; HR and finance are disjoint; no genuine leakage found.
- **Prose ownership:** every source was written by an Author agent; the Coordinator
  did not write source prose. Reviewer findings were returned to owning Authors.
- **Status honesty:** all ten are `reconciled`, not approved. No approval record,
  matrix, PDF or rendering report exists.

## 7. Shell evidence

`git status --short --untracked-files=all -- scenarios/cafe-marte` returned:

```text
?? scenarios/cafe-marte/BRIEF.md
?? scenarios/cafe-marte/corpus.yml
?? scenarios/cafe-marte/documents/markdown/CM-ADM-001-document-control-access-convention.md
?? scenarios/cafe-marte/documents/markdown/CM-FIN-001-canonical-price-promotion-ledger.md
?? scenarios/cafe-marte/documents/markdown/CM-FIN-002-sol-4129-promotion-reconciliation.md
?? scenarios/cafe-marte/documents/markdown/CM-HR-001-rota-leave-pay-band-policy.md
?? scenarios/cafe-marte/documents/markdown/CM-OPS-001-festival-service-amendment.md
?? scenarios/cafe-marte/documents/markdown/CM-OPS-002-supplier-receiving-roast-log.md
?? scenarios/cafe-marte/documents/markdown/CM-PUB-001-harvest-menu-promotional-board.md
?? scenarios/cafe-marte/documents/markdown/CM-PUB-002-festival-hours-access-notice.md
?? scenarios/cafe-marte/documents/markdown/CM-STF-001-counter-service-shift-procedure.md
?? scenarios/cafe-marte/documents/markdown/CM-STF-002-shift-briefing-escalation-directory.md
?? scenarios/cafe-marte/fact-ledger.yaml
?? scenarios/cafe-marte/reports/progress.md
?? scenarios/cafe-marte/staff.yml
```

`git status --short --untracked-files=all -- reports` returned:

```text
?? reports/hypervisor/cafe-marte.md
```

The `reports/hypervisor/` file is Hypervisor-owned and outside the Coordinator's
scope; the Coordinator did not create or edit it. No Coordinator-owned file exists
outside `scenarios/cafe-marte/`.

## 8. Open items and next gate (G4-era record)

- Hypervisor verified G4: findings dispositions, revised sources, integration
  audit, and capability metadata.
- Historical note: stage 5 and rendering were not yet released at that checkpoint;
  they were later released and completed. See §10–§11.
- Renderer path defect was Hypervisor-owned and was closed before stage 5b.
- CME-009, CME-011 and CME-014 remain unresolved with non-inference instructions.

## 9. R-008 basis extraction (G4 defect D-1)

The G4 resolution found that the renderer escapes raw HTML comments rather than
dropping them, so every trailing `Drafting basis` block would appear as text in the
PDFs. R-008 removed all ten blocks from the ingestion tree and preserved them under
`reports/drafting-basis/`.

### Per-file confirmation

| Document | Basis file | Source now ends at | Deletion confirmed |
|---|---|---|---|
| CM-ADM-001 | `reports/drafting-basis/CM-ADM-001.md` | Revision record | yes |
| CM-STF-001 | `reports/drafting-basis/CM-STF-001.md` | Revision record | yes |
| CM-STF-002 | `reports/drafting-basis/CM-STF-002.md` | Revision record | yes |
| CM-PUB-001 | `reports/drafting-basis/CM-PUB-001.md` | Fiction notice (no revision-record section by approved design, S-12) | yes |
| CM-PUB-002 | `reports/drafting-basis/CM-PUB-002.md` | Fiction notice (no revision-record section by approved design, S-12) | yes |
| CM-FIN-001 | `reports/drafting-basis/CM-FIN-001.md` | Revision record | yes |
| CM-HR-001 | `reports/drafting-basis/CM-HR-001.md` | Approval and revision record | yes |
| CM-OPS-001 | `reports/drafting-basis/CM-OPS-001.md` | Revision record | yes |
| CM-OPS-002 | `reports/drafting-basis/CM-OPS-002.md` | Revision record | yes |
| CM-FIN-002 | `reports/drafting-basis/CM-FIN-002.md` | Approval and revision record | yes |

No source under `documents/markdown/` contains `Drafting`, `<!--`, `-->`, `CME-`,
`BRIEF.md`, `corpus.yml`, `excluded from render` or `coordinator review` outside
front matter. The governance convention still establishes the ledger prefix in
CM-ADM-001 without using the literal `CME-` string.

### R-008 shell evidence

`git status --short --untracked-files=all -- scenarios/cafe-marte` now includes the
ten basis files under `reports/drafting-basis/` in addition to the documents and
plan files listed in section 7. At the time of R-008 no PDF, matrix or approval
record existed; stage 5a later created the matrix and approval record.

## 10. Stage 5a — content approval and evaluation matrix

Stage 5a produced:

- `reports/content-approval.md`: per-document corpus approval, accepted findings
  and limitations, unresolved unknowns, capability/leakage evidence, and an
  explicit statement that rendering, hashes and matrix verification are not
  certified.
- `evaluation/MATRIX.md`: 13 queries x 5 capabilities, using only the eight D-002
  codes, with every cell traced to a real CME- ID. The matrix demonstrates all three
  wires, HR/finance disjointness, one out-of-domain row and the intentional
  quiet-hour abstention.

`documents/README.md` was deliberately **not** written in stage 5a. The renderer's
own index generator links each document to `./pdf/<document_id>.pdf`; those PDFs do
not exist until stage 5b. A hand-written index would either have broken links or
would not match the renderer's output, so it is deferred to the official render.

No `documents/pdf/` directory, `reports/rendering.json`, PDF or render attempt
existed at the end of stage 5a. Stage 5b was then released.

## 11. Stage 5b — official render

The official command was run exactly once:

```sh
.venv/bin/python scripts/render_scenario.py \
  --input-dir scenarios/cafe-marte/documents/markdown \
  --output-dir scenarios/cafe-marte/documents/pdf \
  --corpus-yaml scenarios/cafe-marte/corpus.yml \
  --report scenarios/cafe-marte/reports/rendering.json
```

Results:

| Document | Pages | PDF |
|---|---:|---|
| CM-ADM-001 | 5 | `documents/pdf/CM-ADM-001.pdf` |
| CM-STF-001 | 4 | `documents/pdf/CM-STF-001.pdf` |
| CM-STF-002 | 3 | `documents/pdf/CM-STF-002.pdf` |
| CM-PUB-001 | 2 | `documents/pdf/CM-PUB-001.pdf` |
| CM-PUB-002 | 2 | `documents/pdf/CM-PUB-002.pdf` |
| CM-FIN-001 | 5 | `documents/pdf/CM-FIN-001.pdf` |
| CM-HR-001 | 5 | `documents/pdf/CM-HR-001.pdf` |
| CM-OPS-001 | 4 | `documents/pdf/CM-OPS-001.pdf` |
| CM-OPS-002 | 3 | `documents/pdf/CM-OPS-002.pdf` |
| CM-FIN-002 | 6 | `documents/pdf/CM-FIN-002.pdf` |

- Exactly ten PDFs exist, one per document ID, no extras.
- `documents/README.md` was generated by the renderer's corpus-index path. It links
  each document to `./pdf/<document_id>.pdf`; all ten targets exist.
- `reports/rendering.json` was written with `report_mode: rendered_outputs`.
- A read-only `--report-only` pass wrote `reports/rendering-verify.json`; every
  source and PDF hash, page count and extracted-character count matches the
  original `rendering.json` for all ten documents. No hash mismatch was found.
- A binary grep of `documents/pdf/` for `Drafting`, `excluded from render`,
  `coordinator review`, `CME-`, `BRIEF.md` and `corpus.yml` found no matches.
- Page-level verification was completed against `.venv/_pagetext/`, the extracted
  text of the exact rendered PDFs. `evaluation/MATRIX.md` §9 now carries per-query
  document/page evidence. Counts: 65 cells total; 60 page-verified; 5 unverified
  (all in the out-of-domain `O` row, which has no page lookup); 0 other unverified.
  The page text contains no `Drafting`, `<!--`, `-->`, `CME-`, `BRIEF.md`,
  `corpus.yml`, `excluded from render` or `coordinator review`.
- The three required wires and HR/finance disjointness were confirmed on the pages:
  CM-STF-001 p. 2–3 versus CM-OPS-001 p. 1–2; CM-PUB-001 p. 1 versus CM-FIN-001
  p. 2–3 and CM-FIN-002 p. 4; CM-OPS-002 p. 2–3; CM-ADM-001 p. 3 with CM-HR-001
  p. 1–3 and CM-FIN-001/002 p. 1.
- No page contradicted a matrix cell. No source prose was edited during stage 5b.
  No commit, push or tag was made.
