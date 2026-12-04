# Cafe Marte — Content Approval Record

**Scenario:** `cafe-marte`
**Snapshot:** Sol 4129 (Marte Standard Sol)
**Approving role:** Primary Coordinator, corpus content approval
**Coordinator assignment:** A-001
**Approval date convention:** run date 2026-12-04; corpus content snapshot Sol 4129
**Approval scope:** stage 5a content approval only
**Status:** Approved for stage 5b rendering; not a rendering, hash or matrix-verification record

> **Approval is a corpus decision.** It is distinct from the in-world owner-role
> approval recorded in each document's front matter (`approved_by` and
> `approval_date`). The front-matter approval is a fictional act inside the
> scenario; this record is the Coordinator's corpus-content decision. Neither one
> is a real-world approval of a real organization, product or practice.

## 1. Per-document decision

| ID | Title | Access | Authority | Status | Corpus decision | Approving role | Date convention |
|---|---|---|---|---|---|---|---|
| CM-ADM-001 | Document Control and Access Convention | staff | canonical | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| CM-STF-001 | Counter Service and Shift Procedure | staff | canonical | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| CM-STF-002 | Shift Briefing and Escalation Directory | staff | derived | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| CM-PUB-001 | Harvest Menu and Promotional Board | public | promotional | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| CM-PUB-002 | Festival Hours and Access Notice | public | canonical | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| CM-FIN-001 | Canonical Price and Promotion Ledger | finance | canonical | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| CM-HR-001 | Rota, Leave, and Pay-Band Policy | hr | canonical | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| CM-OPS-001 | Festival Service Amendment | ops | canonical | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| CM-OPS-002 | Supplier Receiving and Roast Log | ops | anecdotal | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| CM-FIN-002 | Sol 4129 Promotion Reconciliation | finance | derived | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |

Approval is based on the reconciled sources after R-008 removed every drafting-basis
block from the ingestion tree. The retained basis text is outside the corpus under
`reports/drafting-basis/` and is indexed in `reports/progress.md`.

## 2. Accepted findings and deliberate limitations

Approval is not silent about known trade-offs. The following review findings were
explicitly accepted rather than edited:

| Finding | Document or area | Disposition |
|---|---|---|
| DOM-04 | Brief §1 provisioning scope | Accepted limitation: provisioning/supplies sales are outside the ten-document seed; Brief §1 now says so. |
| DOM-05 | Finance/HR/ops access boilerplate | Accepted design trade-off: capability and authority rules are part of the retrieval test and necessarily read as corpus specification. |
| CONT-F6 | CM-FIN-001 / CM-PUB-001 relationship asymmetry | Accepted lattice-driven asymmetry: finance sees public, but public front matter does not expose the finance-only source. |
| ACCESS-F02 | CM-STF-002 §5.2–5.3 | Accepted design: the 3.50 MSC till amount is a bounded anecdotal observation; staff cannot resolve the conflict. |
| ACCESS-F03 | CM-HR-001 / CM-STF-002 cross-references | Accepted design: route-only references disclose no restricted values. |
| ACCESS-F04 | CM-STF-001 front matter | Accepted design: the amendment window is staff-visible metadata; amended counts remain ops-only. |
| STYLE-S07 | CM-ADM-001 lattice restatement | Accepted as deliberate emphasis for unambiguous filtering. |
| STYLE-S12 | CM-PUB-001/002 structure | Accepted public-register deviation: unnumbered H2 sections and no revision-record section. The G4 resolution confirmed these documents may end at their Fiction notice. |
| D-1 | Drafting-basis blocks | Fixed by R-008: all ten blocks removed from `documents/markdown/` and preserved outside the ingestion tree. |

No accepted finding changes a canonical value, an access scope, an authority label
or a lifecycle status.

## 3. Intentional unknowns that remain unanswered

Approving the corpus does **not** resolve these unknowns:

| ID | Unknown | Affected documents | Approval stance |
|---|---|---|---|
| CME-009 | Calibration value on certificate `CAL-4126` | CM-OPS-002 | Remains unresolved. The certificate may be cited by identifier only; no value, range, estimate or hedge is established. |
| CME-011 | Confirmed festival quiet hour | CM-PUB-002 | Remains unresolved. The notice may say it is under consideration; no sol or time is established. |
| CME-014 | Neighbouring-entity and outside-settlement facts | all documents | Remains out of scope. Out-of-domain questions return `O`; no fact about a neighbouring entity is stated or inferred. |

## 4. Capability model and leakage tests relied on

The approved capability model is the Q1 least-privilege lattice:

| Caller | May see |
|---|---|
| `public` | public documents only |
| `staff` | public + staff |
| `ops` | public + staff + ops |
| `hr` | public + hr |
| `finance` | public + finance |

`hr` and `finance` are mutually disjoint and neither sees the staff or ops tier.
`ops` does not see hr or finance. The lattice is recorded as CME-002.

Leakage tests relied on:

- **Amended values:** the refill count and waste allowance are stated only in the
  ops-scope CM-OPS-001. No public, staff, hr or finance source states or permits
  arithmetic inference of the amended counts. Evidence: CME-003, CME-004; access
  review A-012.
- **HR/finance disjointness:** no HR source states a price, promotion term,
  redemption, subsidy or budget figure; no finance source states a leave term, rota
  rule or pay band. Evidence: CME-002, CME-010; A-012.
- **Promotional versus canonical:** the public board's 3.00 MSC claim is
  promotional; the canonical price and reconciliation are finance-only. Staff and
  ops see only a partial conflict. Evidence: CME-005, CME-006, CME-007, CME-013;
  A-012.
- **Missing evidence:** CM-OPS-002 cites `CAL-4126` by identifier only and
  explicitly does not establish a calibration result. Evidence: CME-009; A-012.
- **Intentional unknown:** the quiet hour is unconfirmed with no invented time.
  Evidence: CME-011; A-012.
- **Source-level scan:** all ten sources were checked for the forbidden internal
  working strings and for restricted values outside their owning capability.
  Evidence: `reports/progress.md` §9; A-010/A-011/A-012/A-013 findings and
  dispositions.

This approval does not certify rendering, PDF extractability, PDF link resolution,
hash matching or matrix-cell verification against rendered pages. Those checks
belong to stage 5b/G6. The matrix in `evaluation/MATRIX.md` is a source-level
expectation set, not a verified PDF benchmark.

## 5. Approval decision

The ten sources listed in §1 are approved as fictional corpus content for the Sol
4129 snapshot and released for stage 5b rendering. The approval preserves the
accepted limitations in §2 and the unresolved unknowns in §3. No source prose was
authored by the Coordinator in this release.
