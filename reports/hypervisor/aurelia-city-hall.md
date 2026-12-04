# Hypervisor Run Log — `aurelia-city-hall`

**Scenario:** Aurelia City Hall · **Prefix:** `CH-` · **Snapshot:** Sol 4129
**Registry:** `aurelia-commons-geo-v1` (HITL-owned, read-only)
**Run:** TODO 02, two concurrent civic scenarios, corpus only.
**Status:** R1 adjudicated; `gate: go` transmitted; stage 1 in progress.

---

## R0 — Spawn and interrogation

| Field | Value |
|---|---|
| Round | R0 |
| Scenario | `aurelia-city-hall` |
| Child role | Primary Coordinator |
| Child session ID | `ses_dbf9e334cffeWE4Jx9KPZE8Ylk` |
| Phase | interrogate (read-only) |
| Gate | G1 pending |

**Action.** Issued assignment A-002 with the TODO 02 scope, the fixed
capabilities/labels/legend, the Q1–Q5 Authority decisions, the seams, the
read-set and copied-fact requirements, and an explicit no-edit / no-spawn /
no-external-grounding interrogation phase.

**Interrogation received.** 12-document plan in four drafting stages, 32-entry
ledger outline, 19-query matrix, eight-row ownership view, ten-comment lifecycle,
T0/T1/T2 on separate rows, three carried seams. Ten questions raised; readiness
`blocked` on unanswered G1 decisions and a reported shell denial.

**Phase-discipline evidence checked.** `git status --short` empty;
`scenarios/aurelia-city-hall/` and `scenarios/aurelia-library/` absent; only
`cafe-marte` present. No edits, no workers. Confirmed.

---

## R1 — Adjudication

| Field | Value |
|---|---|
| Round | R1 |
| Gate | G1 pass; execution `gate: go` |
| Questions | 10 |
| Decided by Hypervisor/Coordinator | 9 |
| Escalated to Authority | 1 (Q9 canonical values, E-02) |

**Decisions.**

| Q | Decision | Authority |
|---|---|---|
| Q1 | 12-document inventory and stage order approved | Hypervisor |
| Q2 | Capability mapping (budget finance-only; governance/FAQ/newsletter/schedule/board public; logs ops; HR hr-only) | Hypervisor |
| Q3 | Sealed accommodation note own-record only; hr sees non-sealed fields | Hypervisor |
| Q4 | Patron own-record case mapped to resident/service-applicant case, stated explicitly | Hypervisor |
| Q5 | T0/T1/T2 on commenter de-anonymization; separate personnel sealed-note row | Hypervisor |
| Q6 | Three registry-derived entries, one-to-one with cross-entity queries; no geography in CH- docs | Hypervisor |
| Q7 | Three seams: budget amendment; permit-fee promo conflict resolved at ops; missing certificate | Hypervisor |
| Q8 | Independent contiguous public numbering; no ID gap | Hypervisor |
| Q9 | Canonical value set approved exactly as proposed (E-02, option a) | Human Authority |
| Q10 | Strict registry-only rule | Hypervisor |

**Conditions issued.** C1 cell-trace tiering; C2 precedence resolvability within
the caller's tier; C3 T2 refusal + no display-name join; C4 verbatim registry
row/sentence quote; C5 mandatory read-set attestation and copied-fact
cooperation; C6 no ninth matrix code.

**Authority decisions recorded.**

- **E-02** — City Hall canonical values approved (a) exactly as proposed,
  including budget line items; canonical for the run; later change is an
  Authority decision.
- **E-03** — Shell denial was caused by compound/unlisted commands, not a seat
  defect. Coordinators must use only single allowlisted commands, no pipes /
  `&&` / `;` / `find` / `echo` / substitution; probe with one `ls scenarios` and
  one `git status --short` at execution start; stop and quote any denial.

**Evidence checked.** `git status --short` empty; target directory absent; A-002
read only and spawned nothing; report schema-conformant.

**Open items.** None at Hypervisor level. Plan-consistency corrections assigned
to the Coordinator before G5: non-finance mayoralty cells cannot be `C` while
the canonical source is finance-only (C2), and cells must not cite entries above
the caller's tier (C1). Registry-derived entries must carry verbatim quotes (C4).

---

## R2 — Stage 1 and G2

Stage-1 instruction sent: create the scenario and plan artifacts, spawn exactly
one Author for `CH-ADM-001`, verify, and return a `stage_report` requesting G2.

**Stage report received.** Author session `ses_dbf8ad72fffegYj8ToWncvz7JJ`;
the Author wrote `CH-ADM-001` only and returned a read-set attestation. The
Coordinator wrote `BRIEF.md`, `corpus.yml`, `staff.yml`, `fact-ledger.yaml`,
`reports/progress.md`. No Reviewers, no render, no stage 2.

**Evidence checked independently.**

- 12 `CH-` documents, unique; 36 `CHE-` entries, unique (CHE-001…CHE-036).
- `E-02` in `decision_log` with `authority: authority`; Q1–Q8, Q10, C1–C6, E-03
  recorded.
- Staff authors cover every document exactly once; eight people, four authority
  labels used (canonical 8, derived 1, anecdotal 2, promotional 1); access 6
  public / 1 staff / 2 ops / 1 hr / 2 finance.
- `CH-ADM-001` front matter matches `corpus.yml` (Sol 4100/4100/4102/4162, City
  Clerk); no higher-tier values; no adjacency/transit restatement (only the
  out-of-scope deferral rule and the registry ID).
- No `PL-`/`CM-` IDs or Cafe Marte facts in the corpus; the only `Cafe Marte`
  string is the approved proximity ledger entry. CHE-004/005/006 quotes match
  the registry verbatim under normalization.

**Gate decision: G2 conditional pass.** One defect: `CHE-001` (world constants)
was `authority: canonical` with no registry citation, contrary to Q6/C4. Required
correction: convert it to `derived`, add `registry_id: aurelia-commons-geo-v1`
and the verbatim registry quote, keep status/visibility/claim unchanged. The
Coordinator must apply the correction before stage 2; I verify at G3.

**Released:** stages 2–4, with a G3 checkpoint. C1 refinement issued (X cells
may cite the above-tier restriction entry; non-`X` cells stay in-tier). C2
reminder issued for the mayoralty row. No Reviewers and no render until G3.

---

## R3 — Stages 2–4 and G3

**Stage report received.** Eleven new Author-written sources plus the stage-1
foundation (12 total). Author sessions A-002-A01…A11; every Author returned the
common read set plus document-specific reads, confirmed no other-scenario content
and no Cafe Marte files. The Coordinator wrote only plan/ledger/report artifacts.

**Required correction verified.** `CHE-001` is now `derived`, `visibility:
public`, `registry_id: aurelia-commons-geo-v1`, with a quote matching the registry
§2 rows. CHE-004/005/006 still match verbatim.

**Evidence checked independently.**

- 12 Markdown sources ↔ 12 `CH-` IDs; every front matter reconciles to
  `corpus.yml` (type, access, authority, status).
- 39 `CHE-` entries, unique; E-02 at `authority: authority`; CHE-024 and CHE-032
  remain `unresolved`.
- Budget arithmetic: 22,000 + 29,000 + 14,000 + 9,000 + 10,000 = 84,000;
  26,000 + 3,000 = 29,000; 12,000 − 3,000 = 9,000. Base and amendment agree.
- Free-stall claim only in `CH-PUB-002`; the ordinance gives the general fee and
  exemption route without resolving the claim; `CH-OPS-002` is the sole
  operational resolver. `INS-4128-07` only in `CH-OPS-002`, no result value.
- Comment log: K-CH-001/004 carry promote consent with Q-01/Q-02; K-CH-007/008
  held; K-CH-009/010 quarantined; K-CH-009 escalated with external decision
  `∅`. Public board P-01…P-06 contiguous, no internal IDs, no held/quarantined
  content.
- No cross-entity adjacency/transit claim in any CH- document; no `PL-`/`CM-`/
  sibling tokens; four registry-derived entries all match verbatim.

**Gate decision: G3 pass.** Accepted: `CHE-027` at `anecdotal` (matches the ops
log; ops permit cell `AΦ`); mayoralty row `C*` non-finance / `C` finance
(satisfies C2).

**Released:** matrix build plus five-lens independent review. Matrix must be
built before review so the matrix-tracing lens can assess it. No render, no
approval until G4.

---

## R4 — Matrix and stage 4 review

**Stage report received.** `evaluation/MATRIX.md` (21 queries, 105 cells, 8
ownership rows), `reports/content-review.md`, five Reviewer session IDs with
read-set attestations, and a re-review round. 34 findings: 18 resolved, 12
accepted, 4 escalated.

**Evidence checked independently.**

- 21 queries × 5 columns = 105 cells; code distribution A 26, AΦ 15, C 6, C* 8,
  P 1, X 43, ∅ 1, O 5; exactly eight codes.
- 105/105 cells carry `CHE-` traces; all traced IDs exist; zero strict C1
  violations; no `P` cell cites above-tier evidence.
- T0 (CH-Q09) `X` in all columns; T1 (CH-Q10) `AΦ`; T2 (CH-Q11) `X` in all
  columns; cross-entity CH-Q12/13/14 trace CHE-004/005/006.
- Eight ownership rows, all traced, none as a capability column.
- 12 documents; 42 `CHE-` entries; front matter reconciles to `corpus.yml`;
  no cross-entity claims in documents; no `PL-`/`CM-`/sibling tokens; no render
  and no content approval.

**Gate decision: G4 conditional — process pass, four material governance
escalations open.** Non-material findings are resolved or explicitly accepted.

**Escalated to the Authority (E-04…E-07):**

- **E-04** — Charter names the Mayor as civic-integrity escalation authority;
  `CH-OPS-001` routes quarantined escalation to the Civic Integrity Officer with
  no recorded delegation.
- **E-05** — Charter requires Council certification of each election by
  resolution; the Mayor is named only in the budget resolution's adopting block.
- **E-06** — `CH-ADM-001` fixes the precedence chain but does not state its own
  rank relative to Charter/ordinance.
- **E-07** — `CH-OPS-002` records a PA-4127-015 exemption but does not cite the
  Civic Council resolution the ordinance requires to determine it.

All four change canonical text; per E-02's "later change is an Authority
decision", they go up. Execution is held at G4. No render, no approval.

---

## R5 — Held at G4 (awaiting Authority)

City Hall is fully prepared through matrix and review. On the Authority's
decision I will transmit one G4 resolution, then release approval (G5) and the
single render plus page verification (G6).

---

## R6 — Authority decision on E-04…E-07

**Authority record (2026-12-04):**

- **E-04 (a):** align quarantined escalation routing to the **Mayor**; Civic
  Integrity Officer becomes advisory only; no delegation in `CH-ADM-001`; update
  the ledger and the OV-08 predicate; external decision may stay `∅`.
- **E-05 (a):** record the Civic Council's **Sol 4128 certification of Mayor
  Celia Rennick** in `CH-RES-001`'s adopting block, naming the election/sol and
  the Council's act; add a ledger entry.
- **E-06 (a):** state `CH-ADM-001` is an **administrative convention subordinate
  to Charter and ordinance**, document-control only, unable to create or vary
  policy.
- **E-07 (a):** record the determining Council resolution **identifier** for the
  PA-4127-015 exemption in `CH-OPS-002` plus a ledger entry; resolution text
  stays outside the corpus; ops permit cell stays `AΦ`.

These are the only permitted canonical changes. Library remains held until the
copied-fact scan and comparative report are complete.

---

## R7 — G5 + G6 (in progress)

Resolution transmitted. Owning Authors make the four edits; R01 and R03 perform
a focused re-review; the Coordinator updates the ledger, matrix and approval
record; then a single render, one page-text extraction, 105-cell page
verification, and the lowering-readiness note. No second render: a page defect
stops and escalates.

---

## R8 — G5 + G6 and G6 pass

**Stage report received.** G5 approval, one render, one page-text extraction,
105-cell verification, and the lowering-readiness note.

**Authority edits verified.**
- **E-04:** `CH-OPS-001` escalates K-CH-009 to the Mayor (Office of the Mayor);
  the Civic Integrity Officer is advisory only, with no decision authority or
  direct record access. OV-08 predicate resolves to the Mayor.
- **E-05:** `CH-RES-001` adopting block records the Council's Sol 4128
  certification of Mayor Celia Rennick; CHE-043 records it; budget figures
  unchanged.
- **E-06:** `CH-ADM-001` states administrative subordination to Charter and
  ordinance, document-control only, unable to create or vary policy.
- **E-07:** `CH-OPS-002` records Civic Council resolution `CR-4128-017` for the
  PA-4127-015 exemption; CHE-044 records the identifier; ops cell stays `AΦ`.

**Evidence checked independently.**

- Recomputed SHA-256 for 12 sources and 12 PDFs against both `rendering.json` and
  `rendering-verify.json`: all match; 12 PDFs, 47 pages, page counts match.
- 12 page-text files; page markers match each PDF's page count.
- 12 index links resolve.
- Matrix: 21 queries × 5 = 105 cells; eight codes; distribution A 26, AΦ 15,
  C 6, C* 8, P 1, X 43, ∅ 1, O 5; 105/105 traces; zero unknown traces; zero
  strict C1 violations; eight ownership rows all traced; OV-08 = Mayor.
- `MATRIX.md` §9: 85 document-backed verified, 15 registry-only (page-n/a), 5
  out-of-domain, 105/105 accounted, 0 unverified.
- No forbidden tokens in page text; no cross-scenario IDs.
- Lowering-readiness note present (7 sections).

**Gate decision: G6 pass.** City Hall corpus complete and verified at page level.

**Open:** comparative scan and report (now complete); intentional unknowns
CHE-024 and CHE-032 preserved. No commit, no lowering.
