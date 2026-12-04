# Aurelia City Hall — Content Review Record

**Scenario:** `aurelia-city-hall`
**Coordinator:** Primary Coordinator, assignment A-002
**Snapshot:** Sol 4129
**Review gate:** G4 (findings collected; material escalations listed)
**Status:** Five independent lenses complete; non-material corrections applied and re-reviewed. Four material governance findings remain escalated to the Hypervisor.

> This is a Coordinator review record. It is not source prose and not the content
> approval record. All people, roles, values and dates are fictional.

## 1. Reviewers and sessions

| Assignment | Lens | Reviewer seat | Session ID | Read-only attestation |
|---|---|---|---|---|
| A-002-R01 | Civic governance and document precedence | reviewer | `ses_dbf71213dffenYszhTlLslePuR` | yes |
| A-002-R02 | Continuity, dates and fiscal aggregation | reviewer | `ses_dbf71213bffecndMMlJTwDFNP6` | yes |
| A-002-R03 | Access, privacy and comment lifecycle | reviewer | `ses_dbf71212cfferiLBPKrSn31wxQ` | yes |
| A-002-R04 | Retrieval answerability and matrix tracing | reviewer | `ses_dbf71212cffdku56bVzXdTcmdq` | yes |
| A-002-R05 | Voice, readability and fiction notice | reviewer | `ses_dbf71212bffe643rYLmttUOJLD` | yes |

All five read only `scenarios/aurelia-city-hall/`, `AGENTS.md`, `docs/`, the
registry, and the engine workflow doc. None opened `scenarios/cafe-marte/` or
`scenarios/aurelia-library/`. None edited, approved or spawned. Reviewers have no
shell, so no Reviewer ran `git status --short`.

## 2. Findings and dispositions

| ID | Lens | Document | Severity | Finding | Disposition |
|---|---|---|---|---|---|
| R01-F1 | Governance | CH-OPS-001 / CH-ADM-001 / CH-CHR-001 | high | Escalated quarantine review routes to the Civic Integrity Officer while the Charter names the Mayor as escalation authority; no delegation is recorded. | **RESOLVED by E-04.** Route now goes to the Mayor (Office of the Mayor); Civic Integrity Officer is advisory only; no delegation added to CH-ADM-001. |
| R01-F2 | Governance | CH-RES-001 / CH-CHR-001 | medium | The Charter requires election certification by resolution; the current Mayor is named only in a budget resolution. No certification resolution is in the corpus. | **RESOLVED by E-05.** CH-RES-001's adopting block now records the Civic Council's certification of the Sol 4128 election of Mayor Celia Rennick; CHE-043 records the fact. |
| R01-F3 | Governance | CH-ADM-001 | medium | The staff-scope convention fixes the precedence chain but its own rank relative to Charter/ordinance is unstated. | **RESOLVED by E-06.** CH-ADM-001 now states it is an administrative convention subordinate to the Charter and ordinance, governs document control only and cannot create or vary policy. |
| R01-F4 | Governance | CH-OPS-002 | medium | PA-4127-015 exemption is recorded without the Civic Council resolution the ordinance requires. | **RESOLVED by E-07.** CH-OPS-002 records Civic Council resolution CR-4128-017 as the determining resolution; text remains outside the corpus; CHE-044 records the identifier. |
| R01-F5 | Governance | CH-OPS-001 / CH-OPS-002 | low | Different authority labels on the two operational logs. | **RESOLVED by acceptance.** CHE-042 records the intended split: CH-OPS-001 canonical for status/consent events; CH-OPS-002 anecdotal for permit observations. |
| R01-F6 | Governance | CH-OPS-002 | low | A general accuracy rule appeared inside an anecdotal log. | **RESOLVED.** §3 rewritten as a record-specific application; ordinance remains the rule source. |
| R01-F7 | Governance | CH-PUB-003 | low | Issued-by versus approved-by wording. | **RESOLVED.** §1 now distinguishes issue by Public Works and Greens from adoption by the Civic Council. |
| R02-F1 | Continuity | CH-PUB-001 | high | Sol 4122 FAQ cited the Sol 4126 schedule and Sol 4129 budget. | **RESOLVED.** Reissued Sol 4129, version 1.1; stale Sol 4122 entries retained; corpus.yml dates updated. Re-review: resolved. |
| R02-F2 | Continuity | CH-OPS-002 | high | Sol 4128 log cited the Sol 4129 newsletter. | **RESOLVED.** Re-dated Sol 4129; corpus.yml dates updated. Re-review: resolved. |
| R02-F3 | Continuity | CH-OPS-002 | low | Exemption provenance gap. | **ESCALATED** with R01-F4. |
| R02-F4 | Continuity | CH-OPS-001 | low | CHE-039 cited A-002-A10, absent from the decision log. | **RESOLVED.** A-002-A10 added to the decision log. |
| R03-F1 | Access | CH-ADM-001 / CH-HR-001 / CHE-034 | medium material | Own-record predicate did not explicitly reconcile with document access_scope. | **RESOLVED.** CH-ADM-001 §7 and CH-HR-001 §6 now state the orthogonal row-level model; MATRIX §6 states it. Re-review: resolved. |
| R04-F1 | Matrix | MATRIX CH-Q21 | medium | Q21 used A for a derived FAQ summary. | **RESOLVED.** Public/staff/ops/hr recoded AΦ; finance remains A. |
| R04-F2 | Matrix | MATRIX OV-02 | medium | External decision ∅ was untraced. | **RESOLVED.** CHE-032 added to OV-02. |
| R04-F3 | Matrix | MATRIX CHE-040 | low | CHE-040 is unexercised as a cell trace. | **ACCEPTED.** CHE-040 is supporting context for the public directory; MATRIX §4 says so. |
| R04-F4 | Matrix | MATRIX CH-Q17 | low | Newsletter linkage untraced. | **RESOLVED.** CHE-038 added to Q17 ops trace. |
| R04-F5 | Matrix | MATRIX X cells | low | Generic refusal cells cite CHE-002 only. | **ACCEPTED.** MATRIX §4 notes CHE-002 is the accepted restriction entry; document scopes are in corpus/front matter. |
| R04-F6 | Matrix | MATRIX OV-06 | low | Sealed note appeared to assert field presence. | **RESOLVED.** Field marked "(if present)". |
| R04-RR1-F1 | Matrix | MATRIX Q12-Q14 | low | Registry-derived Q12-Q14 are A while document-derived Q21 is AΦ. | **ACCEPTED.** MATRIX §4 distinguishes HITL registry ground truth from document-derived summaries. |
| R04-RR1-F2 | Matrix | MATRIX CHE-040 | low | Residual CHE-040 note. | **ACCEPTED** as supporting context. |
| R04-RR1-F3 | Matrix | MATRIX X cells | low | Residual trace-precision note. | **ACCEPTED** with the CHE-002 restriction note. |
| R05-F1 | Voice | CH-ADM-001 | major | Meta-corpus language in body prose and audience field. | **RESOLVED.** Body recast; audience field fixed. Re-review: resolved. |
| R05-F2 | Voice | CH-PUB-002 | major | Opening and market announcement read as drafting rationale. | **RESOLVED.** Rewritten in promotional mayoral voice; exact facts and quotes retained. Re-review: resolved. |
| R05-F3 | Voice | CH-PUB-001 | major | FAQ self-diagnoses its stale entries. | **ACCEPTED as deliberate.** The explicit stale labels are the precedence cue required by the scenario; retained. |
| R05-F4 | Voice | CH-PUB-004 | minor | Administrative tone on the public board. | **ACCEPTED as deliberate.** The moderation/consent note is required evidence for the comment lifecycle. |
| R05-F5 | Voice | CH-PUB-001 | minor | Precedence disclaimer follows the revision record. | **ACCEPTED as minor style variation.** |
| R05-F6 | Voice | CH-ADM-001 / CH-CHR-001 / CH-HR-001 | minor | Control blocks omitted an Issued row. | **RESOLVED.** Issued rows added; CH-HR-001 row order corrected on re-review. |
| R05-F7 | Voice | Multiple | minor | Repeated cross-entity boundary boilerplate. | **ACCEPTED as deliberate Q10 boundary notice.** |
| R05-F8 | Voice | CH-RES-001 / CH-RES-002 | minor | Repeated budget restatement. | **ACCEPTED as deliberate arithmetic clarity.** |
| R05-F9 | Voice | CH-PUB-002 / CH-PUB-004 | minor | Mixed numbered/unnumbered public-document structure. | **ACCEPTED as deliberate style variation.** |
| R05-RR1-F1 | Voice | CH-PUB-001 | major | Stale self-diagnosis not changed. | **ACCEPTED as deliberate** (same as R05-F3). |
| R05-RR1-F2 | Voice | CH-HR-001 | minor | Issued row out of order. | **RESOLVED.** Moved after Version. |
| R05-RR1-F3 | Voice | CH-ADM-001 | minor | Residual meta-corpus metadata. | **ACCEPTED as metadata.** Relationship scope and ledger-table description are plan metadata, not body prose. |

## 3. Re-review results

| Re-review | Reviewer | Scope | Result |
|---|---|---|---|
| A-002-R02-RR1 | R02 | CH-PUB-001 and CH-OPS-002 date fixes | Both high findings resolved; no new date/continuity defect. One low collateral corpus.yml key-fact note, corrected by the Coordinator. |
| A-002-R03-RR1 | R03 | Own-record model | Prior material finding resolved; no residual privacy/access defect. |
| A-002-R04-RR1 | R04 | Matrix corrections | Corrections verified; distribution 26/15/6/8/1/43/1/5 = 105; 105/105 traced; no mis-traced cell. |
| A-002-R05-RR1 | R05 | Voice and control-block fixes | CH-ADM-001 and CH-PUB-002 major findings resolved; CH-PUB-001 stale-label finding accepted as deliberate; CH-HR-001 row order fixed. |
| A-002-R01-RR2 | R01 | E-04..E-07 focused review | Residual: CH-ADM-001 §12 mayoral routing not propagated; CH-RES-001 certification timing; CH-ADM-001 §6 wording; CH-OPS-002 table/revision metadata. All routed to Authors. |
| A-002-R03-RR2 | R03 | E-04 access focused review | Residual: CH-ADM-001 §12 routing; CIO advisory access path; stale staff.yml roles. All routed. |
| A-002-R01-RR3 | R01 | Residual verification | All prior residuals resolved; one low CH-OPS-002 control-block convention, fixed by adding Original issue Sol 4128. |
| A-002-R03-RR3 | R03 | Residual verification | All prior residuals resolved; no residual access/privacy defect. |

## 4. Material items resolved by Authority decisions

The four material items were decided by the Authority and applied by the owning
Authors:

1. **E-04 / R01-F1** — quarantined escalation now routes to the Mayor (Office of the
   Mayor); the Civic Integrity Officer is advisory only; no delegation was added to
   CH-ADM-001.
2. **E-05 / R01-F2** — CH-RES-001's adopting block records the Civic Council's
   certification of the Sol 4128 election of Mayor Celia Rennick; CHE-043 records it.
3. **E-06 / R01-F3** — CH-ADM-001 states its administrative subordination to the
   Charter and ordinance and that it cannot create or vary policy.
4. **E-07 / R01-F4 / R02-F3** — CH-OPS-002 records Civic Council resolution
   CR-4128-017 as the determining resolution for the PA-4127-015 exemption; the
   resolution text remains outside the corpus; CHE-044 records the identifier.

Focused re-review by R01 and R03 follows.

## 5. Matrix review summary

- Rows: 21 queries.
- Capability cells: 105.
- Code distribution: A 26, AΦ 15, C 6, C* 8, P 1, X 43, ∅ 1, O 5.
- Trace coverage: 105/105; untraced 0.
- Ownership view: 8 rows, 8/8 traced, 0 capability columns.
- Ninth code: none.
- Page status: source-level matrix; G6 page verification pending. Cross-entity and
  out-of-domain rows are page-n/a by design.

## 6. Review conclusion

The five lenses are complete. Non-material findings are resolved or explicitly
accepted. Four material governance items are escalated. No Reviewer edited,
approved or spawned. No content approval or render has been performed.
