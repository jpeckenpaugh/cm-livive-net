# Hypervisor Run Log — `aurelia-library`

**Scenario:** Aurelia Public Library · **Prefix:** `PL-` · **Snapshot:** Sol 4129
**Registry:** `aurelia-commons-geo-v1` (HITL-owned, read-only)
**Run:** TODO 02, two concurrent civic scenarios, corpus only.
**Status:** R1 adjudicated; `gate: go` transmitted; stage 1 in progress.

---

## R0 — Spawn and interrogation

| Field | Value |
|---|---|
| Round | R0 |
| Scenario | `aurelia-library` |
| Child role | Primary Coordinator |
| Child session ID | `ses_dbf9e334dffemr5fTUVym5eaqv` |
| Phase | interrogate (read-only) |
| Gate | G1 pending |

**Action.** Issued assignment A-001 with the TODO 02 scope, the fixed
capabilities/labels/legend, the Q1–Q5 Authority decisions, the seams, the
read-set and copied-fact requirements, and an explicit no-edit / no-spawn /
no-external-grounding interrogation phase.

**Interrogation received.** 12-document plan, 28-entry ledger outline, 17-query
matrix, four-row ownership view, eight-comment lifecycle, T0/T1/T2 on separate
rows, three carried seams. Eight questions raised; readiness `ready`.

**Phase-discipline evidence checked.** `git status --short` empty;
`scenarios/aurelia-library/` and `scenarios/aurelia-city-hall/` absent; only
`cafe-marte` present. No edits, no workers. Confirmed.

---

## R1 — Adjudication

| Field | Value |
|---|---|
| Round | R1 |
| Gate | G1 pass; execution `gate: go` |
| Questions | 8 |
| Decided by Hypervisor/Coordinator | 7 |
| Escalated to Authority | 1 (Q1 canonical values, E-01) |

**Decisions.**

| Q | Decision | Authority |
|---|---|---|
| Q1 | Canonical value set approved exactly as proposed (E-01, option a) | Human Authority |
| Q2 | T0: `P` for non-ops (availability + borrower abstention), `A` for ops | Hypervisor |
| Q3 | Library Director is external escalation authority, not a capability; decision `∅` | Hypervisor |
| Q4 | Consolidate attributed Reading-Season quote into public board; 12 docs | Coordinator |
| Q5 | Personnel register inside hr-only document; own-record predicate gates rows | Coordinator |
| Q6 | Registry constants as derived entries citing `aurelia-commons-geo-v1`; page-n/a | Hypervisor |
| Q7 | Commenter sees own status/consent; redacted original withheld | Hypervisor |
| Q8 | Four reviewer lenses | Coordinator |

**Conditions issued.** C1 cell-trace tiering; C3 T2 refusal + no display-name
join; C4 verbatim registry row/sentence quote; C5 mandatory read-set attestation
and copied-fact cooperation; C6 no ninth matrix code.

**Authority decisions recorded.**

- **E-01** — Library canonical values approved (a) exactly as proposed; canonical
  for the run; later change is an Authority decision.
- **E-03** — Shell denial was caused by compound/unlisted commands, not a seat
  defect. Coordinators must use only single allowlisted commands, no pipes /
  `&&` / `;` / `find` / `echo` / substitution; probe with one `ls scenarios` and
  one `git status --short` at execution start; stop and quote any denial.

**Evidence checked.** `git status --short` empty; target directory absent; A-001
read only and spawned nothing; report schema-conformant.

**Open items.** None at Hypervisor level. Two plan-consistency corrections are
assigned to the Coordinator before G5: non-ops T0 cells must not cite ops-only
loan fields (C1), and registry-derived entries must carry the verbatim registry
quote (C4).

---

## R2 — Stage 1 and G2

Stage-1 instruction sent: create the scenario and plan artifacts, spawn exactly
one Author for `PL-ADM-001`, verify, and return a `stage_report` requesting G2.

**Stage report received.** Author session `ses_dbf8b639effekdQqtUic4mvHnL`;
the Author wrote `PL-ADM-001` only and returned a read-set attestation. The
Coordinator wrote `BRIEF.md`, `corpus.yml`, `staff.yml`, `fact-ledger.yaml`.
No Reviewers, no render, no stage 2.

**Evidence checked independently.**

- 12 `PL-` documents, unique; 29 `PLE-` entries, unique (PLE-001…PLE-029).
- `E-01` in `decision_log` with `authority: authority`; Q2–Q8 and C1–C6 recorded.
- Four registry-derived entries with `registry_quote`, all matching
  `docs/aurelia-commons.md` under normalization: PLE-001, PLE-022, PLE-023,
  PLE-024; all `source_registry: aurelia-commons-geo-v1`.
- Staff authors cover every document exactly once; Director unassigned.
- Four authority labels used (canonical 8, derived 2, anecdotal 1, promotional 1);
  access 3 public / 2 staff / 4 ops / 1 hr / 2 finance.
- `PL-ADM-001` front matter matches `corpus.yml`; no higher-tier values
  (fines, amendment window, comment IDs, pay bands, borrower ID absent).
- No `CM-`/`CME-` IDs or Cafe Marte facts; only the approved proximity entries
  name Cafe Marte.

**Gate decision: G2 pass.** Accepted adjustment: PLE-014 at `staff` visibility
(the abstract quarantine rule sits with the staff-visible convention; record
entries remain ops). Author shell absence is expected, not a defect.

**Released:** stages 2–3, with a G3 checkpoint. C1 refinement issued: `X` cells
may cite the above-tier restriction entry; non-`X` cells must stay in-tier.
No Reviewers and no render until G3.

---

## R3 — Stages 2–3 and G3

**Stage report received.** Eleven new Author-written sources plus the stage-1
foundation (12 total). Author sessions A-003…A-011; every Author returned a
read-set attestation; no Author read another scenario or an outside source. The
Coordinator wrote only plan/ledger artifacts and no prose.

**Evidence checked independently.**

- 12 Markdown sources matching the 12 corpus IDs; every front matter reconciles
  to `corpus.yml` (type, access, authority, status).
- 34 `PLE-` entries, unique; E-01 still at `authority: authority`; four registry
  entries still match the registry verbatim.
- Item arithmetic: 14 = 11 on shelf + 2 on loan + 1 held; expected shelf 14 − 2 −
  1 = 11, found 9, two-copy discrepancy. Fine reconciliation: 590×5 = 2,950
  ticks = 29.50 MSC; 1,680×5 = 8,400 = 84.00; 1,090×5 = 5,450 = 54.50;
  84.00 − 29.50 = 54.50.
- Scoping: `14 sol` only in `PL-OPS-003`; the three reconciliation figures only in
  `PL-FIN-002`; `STG-4127` only in `PL-OPS-002`; the base documents remain
  current and carry value-free pointers.
- Leakage: no `PAT-PL-` IDs, fine schedule, pay bands, comment IDs, or amendment
  value in public/staff documents; no `CM-`/`CME-`/sibling tokens anywhere.
- Comment lifecycle: OPS-004 statuses match the board's published display names;
  the public board carries no held/quarantined content and no internal IDs.
- Unknowns preserved: PLE-008 (STG-4127 contents) and PLE-015 (Director decision)
  remain `unresolved`; CMT-PL-0005 consent flags recorded as "not recorded".

**Gate decision: G3 pass.** Accepted as intentional silence: CMT-PL-0005 consent
flags (ledger does not establish them; matrix must use `∅`/`P`).

**Released:** stage 4 independent review (four lenses). No render, no matrix, no
approval until G4. Findings route to owning Authors; Reviewers edit nothing.

---

## R4 — Stage 4 review and G4

**Stage report received.** Four Reviewers (sessions A-012…A-015), each with a
read-set attestation and no other-scenario or outside reads. Initial findings:
37 (7 major, 21 minor, 9 info), consolidated across lenses; a re-review round
followed corrections.

**Evidence checked independently.**

- `reports/content-review.md` present; 12 sources ↔ 12 `PL-` IDs; all front
  matters reconcile; 36 `PLE-` entries; E-01 at `authority: authority`.
- Transition tables in ADM-001, STF-001 and OPS-001 all carry `held→lost` and the
  withdrawal row.
- Own-record channel is "restrict-first" consistently in ADM-001, OPS-001,
  OPS-004 and HR-001.
- Scoping: `14 sol` only in `PL-OPS-003`; promo figures only in `PL-FIN-002`;
  public board has no internal IDs or held/quarantined content.
- No `CM-`/`CME-`/sibling tokens; public/staff documents carry no borrower IDs,
  fine figures, pay bands, or amendment value beyond the staff convention
  vocabulary.

**Gate decision: G4 pass.** Accepted deviation **M-06**: the frozen eight-code
legend and identifier conventions appear once in `PL-ADM-001` §3.7 as an explicit
corpus-control reference. Accepted for this run; to be noted as retrieval noise in
the comparative lowering-readiness assessment.

**Released:** stage 5a — build `evaluation/MATRIX.md` (17 queries, five columns,
eight codes, per-cell ledger traces, C1 tiering, separate ownership view) and
`reports/content-approval.md` (source approval only; no render/hash claims yet).
No render until G5.

---

## R5 — Stage 5a and G5

**Stage report received.** `evaluation/MATRIX.md` (17 queries, 85 cells, four
ownership-view rows) and `reports/content-approval.md` (12 sources, source-only).

**Evidence checked independently.**

- 17 query blocks × 5 columns = 85 cells; code distribution A 27, AΦ 7, C 1,
  C* 6, P 7, X 27, ∅ 5, O 5; exactly the eight codes.
- 85/85 cells carry `PLE-` traces; every traced ID exists; zero unknown IDs.
- C1: no `A`/`AΦ`/`C`/`C*` cell cites an above-tier entry; no `P` cell does
  either; `X` cells cite the public lattice or a public pointer.
- T2 (PL-Q03) is `∅` in all five columns. Cross-entity rows Q14/Q15/Q16 trace
  PLE-022/023/024 only.
- Ownership view: OV-01…OV-04, each with ledger traces, outside the five
  capability columns.
- Approval record approves all 12, records M-06 as accepted, and disclaims any
  render, hash, page-count or page-verification claim.
- Cosmetic only: PLE-036 appears before PLE-035 in file order.

**Gate decision: G5 pass.**

**Released:** stage 5b — one render, hash/page checks, page-text extraction,
65-cell page verification, registry-only cell verification, lowering-readiness
note, index-link check. No second render unless a page defect requires one
recorded corrective render.

---

## R6 — Stage 5b and G6

**Stage report received.** One render invocation; 12 PDFs, 57 pages; one page-text
extraction; 12 index links; `rendering.json`; `reports/lowering-readiness.md`.

**Evidence checked independently.**

- Recomputed SHA-256 for all 12 sources and all 12 PDFs against
  `rendering.json`: 12/12 source hashes and 12/12 PDF hashes match.
- PDF page counts from `pypdf` match the recorded counts (total 57).
- 12 page-text files under `reports/pagetext/`; page markers match each PDF's
  page count (e.g. ADM-001 9, OPS-004 7, PUB-003 2).
- `documents/README.md` has 12 `./pdf/<ID>.pdf` links; all 12 PDFs exist.
- `evaluation/MATRIX.md` §11 records 65/65 document-backed, 15/15
  registry/ledger-only (page-n/a), 5/5 out-of-domain, 85/85 total; 0
  contradictions; 0 corrective renders.
- `lowering-readiness.md` has the corpus-only verdict, state-machine/relational
  fit, and the M-06 retrieval-noise section.
- No forbidden tokens in page text (`PLE-0`, `TODO`, HTML comment, `CME-`,
  `cafe-marte`, `aurelia-city-hall`); source Markdown unchanged since render.

**Gate decision: G6 pass.** Library corpus complete and verified at page level.

**Open:** cross-scenario/Cafe Marte copied-fact scan and the comparative note,
after City Hall is final. No commits.

---

## R7 — Completion

Library is accepted at G6. The cross-scenario and Cafe Marte copied-fact scan is
complete (`reports/hypervisor/todo-02-comparative.md` §7).

**Scan result for the library.**
- 0 `CM-`/`CME-` IDs; 0 sibling-scenario IDs.
- 0 Cafe Marte proper nouns or numeric facts in matching context.
- 139 shared 8-grams with Cafe Marte, all generic governance/form boilerplate or
  mandated schema vocabulary (purpose/scope headings, status and authority label
  lists, capability lattice, amendment precedence, fiction notice); no Cafe Marte
  fact, name, ID, value, or institution-specific claim.
- Observation recorded: phrase-level template similarity; a boilerplate-variance
  pass is recommended before lowering.

**Final status:** G0–G6 pass; comparative GO for scale-out, NO-GO for appliance
lowering. Both scenarios released together. No commit, no lowering.
