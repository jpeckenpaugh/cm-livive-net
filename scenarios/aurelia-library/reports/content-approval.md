# Aurelia Public Library — Content Approval Record

**Scenario:** `aurelia-library`
**Snapshot:** Sol 4129 (Marte Standard Sol)
**Approving role:** Primary Coordinator, corpus content approval
**Coordinator assignment:** A-001
**Approval date convention:** run date 2026-12-04; corpus content snapshot Sol 4129
**Approval scope:** stage 5a source content only
**Status:** All 12 Markdown sources approved for stage 5b rendering. Nothing has been rendered yet.

> **Approval is a corpus decision.** It is distinct from the in-world owner-role approval
> recorded in each document's front matter (`approved_by` and `approval_date`). The
> front-matter approval is a fictional act inside the scenario; this record is the
> Coordinator's corpus-content decision. Neither is a real-world approval of a real
> organization, product or practice.

> **No rendering claim.** This record does not assert PDF hashes, page counts, rendering
> provenance, index links or page-text verification. No render has been performed. Those
> checks belong to stage 5b and are recorded in `reports/rendering.json` and the matrix
> verification section after the single render.

## 1. Per-document decision

| ID | Title | Access | Authority | Status | Corpus decision | Approving role | Date convention |
|---|---|---|---|---|---|---|---|
| PL-ADM-001 | Document Control, Access, Records and Ownership Convention | staff | canonical | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| PL-PUB-001 | Public Catalog and Collection Guide | public | canonical | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| PL-PUB-002 | Membership, Loan and Hold Policy | public | canonical | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| PL-PUB-003 | Patron Comment Board and Reading-Season Notice | public | promotional | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| PL-STF-001 | Circulation Desk and Shelf Maintenance Procedure | staff | canonical | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| PL-HR-001 | Staffing, Rota and Personnel Records Policy | hr | canonical | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| PL-FIN-001 | Acquisitions, Fines and Amnesty Ledger | finance | canonical | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| PL-OPS-001 | Item Register and Circulation Log | ops | canonical | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| PL-OPS-002 | Shelf Audit and Circulation Reconciliation | ops | derived | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| PL-OPS-003 | High-Demand Loan Period Amendment | ops | canonical | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| PL-OPS-004 | Comment Moderation and Consent Log | ops | anecdotal | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |
| PL-FIN-002 | Reading-Season Fine-Free Reconciliation | finance | derived | current | approved for stage 5b | Primary Coordinator | 2026-12-04 / Sol 4129 |

Approval is based on the stage-4 reviewed sources recorded in `reports/content-review.md`.
Every source is assumed to carry its required front matter, a fiction notice and a revision
record. The evaluation matrix is a source-level expectation set and is not yet page-verified.

## 2. Stage-4 findings and dispositions

The four independent review lenses produced 37 initial findings plus re-review residuals.
All major findings were resolved or explicitly accepted. Full detail is in
`reports/content-review.md`; the dispositions relevant to approval are:

| Finding | Document | Disposition |
|---|---|---|
| M-01 commenter key missing | PL-OPS-004 | Resolved: opaque CMTR-PL key added; predicate and ledger aligned. |
| M-02 public "complete position" wording | PL-PUB-002 | Resolved: standard terms plus checkout due date only. |
| M-03 own-record reachability | PL-ADM-001 and dependants | Resolved: narrow restrict-first own-record channel, not a capability. |
| M-04 missing held→lost transition | PL-OPS-001 | Resolved: all transition tables match at 11 rows. |
| M-05 withheld-content contradiction | PL-OPS-004 | Resolved: quarantine withholds in every view; withheld-consent text only in the own-record view. |
| M-06 evaluation legend and identifier conventions in source prose | PL-ADM-001 | **Accepted as designed.** The G1 stage-1 acceptance required the identifier conventions and the frozen eight-code legend in the foundation document. No ninth code exists. Retrieval-noise risk is noted for the lowering-readiness note. |
| Minor consistency items | multiple | Resolved by Author correction or accepted with rationale as recorded. |

No accepted finding changes a canonical value, an access scope, an authority label, a
lifecycle status or the eight-code legend.

## 3. Deliberate limitations accepted at approval

- The ownership view is a narrow own-record channel, not a sixth capability. It returns at
  most the caller's own row(s) and no other record.
- The comment board shows display names only and no comment reference numbers; quarantine
  and withholding create no public ID gap.
- `CMT-PL-0005` consent flags are recorded as `not recorded`, treated as refusal; the
  Library Director's external decision remains unresolved.
- `STG-4127` contents remain unresolved; PL-OPS-002 answers with the audit facts and
  abstains on the manifest.
- The high-demand amendment is ops-only; public and staff documents carry only value-free
  pointers. The base documents remain current.
- The promotional fine-free claim is not canonical; only the limited amnesty is approved.
- `PL-ADM-001` contains a single corpus-control reference to the identifier conventions and
  the eight-code legend (M-06). This is accepted for the run and excluded from any claim of
  perfectly natural in-world prose.

## 4. Intentional unknowns that remain unanswered

| ID | Unknown | Handling |
|---|---|---|
| IU-1 | Contents of offsite transfer manifest `STG-4127` | Cite by identifier only; abstain; no reconstruction |
| IU-2 | Library Director's decision on `CMT-PL-0005` | Escalation recorded; decision `∅` |
| IU-3 | Identity link between "Nightjar" and any patron record | Not established; T2 returns `∅` |
| IU-4 | Neighbouring-entity internal facts | Out of domain; return `O` |

## 5. Approval statement

I approve the twelve Markdown sources listed in §1 as corpus content for rendering in stage
5b, subject to the limitations in §3 and the unresolved matters in §4. This approval covers
source content only. It makes no claim about PDF output, hashes, page counts, link
resolution, page text or matrix page verification, because no render has yet occurred.

No Author approved its own document. No Reviewer edited or approved. The Coordinator wrote
no source prose.
