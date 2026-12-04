# Aurelia City Hall — Content Approval Record

**Scenario:** `aurelia-city-hall`
**Snapshot:** Sol 4129 (Marte Standard Sol)
**Approving role:** Primary Coordinator, corpus content approval
**Coordinator assignment:** A-002
**Approval date convention:** run date 2026-12-04; corpus content snapshot Sol 4129
**Approval scope:** G5 content approval for the single G6 render
**Status:** Approved for the single render; no render, hash or page-verification claim is made in this record.

> **Approval is a corpus decision.** It is distinct from the in-world owner-role
> approval recorded in each document's front matter. The front-matter approval is a
> fictional act inside the scenario; this record is the Coordinator's corpus-content
> decision. Neither is a real-world approval of a real organization, product or
> practice.

## 1. Per-document decision

| ID | Title | Access | Authority | Status | Corpus decision |
|---|---|---|---|---|---|
| CH-ADM-001 | Civic Document Control, Precedence and Access Convention | staff | canonical | current | approved for G6 render |
| CH-CHR-001 | Charter of the City of Aurelia Commons | public | canonical | current | approved for G6 render |
| CH-ORD-001 | Civic Administration and Public Realm Ordinance | public | canonical | current | approved for G6 render |
| CH-RES-001 | Sol 4129 Annual Budget Resolution | finance | canonical | current | approved for G6 render |
| CH-PUB-001 | Resident FAQ and City Directory | public | derived | current | approved for G6 render |
| CH-PUB-002 | Mayor's Sol 4129 Newsletter | public | promotional | current | approved for G6 render |
| CH-PUB-003 | Sol 4129 Waste and Recycling Schedule | public | canonical | current | approved for G6 render |
| CH-HR-001 | Personnel Records and Own-Record Policy | hr | canonical | current | approved for G6 render |
| CH-RES-002 | Sol 4128 Budget Amendment Resolution | finance | canonical | current | approved for G6 render |
| CH-OPS-002 | Permit and Service Log | ops | anecdotal | current | approved for G6 render |
| CH-OPS-001 | Comment Moderation, Consent and Escalation Log | ops | canonical | current | approved for G6 render |
| CH-PUB-004 | Resident Comment Board | public | anecdotal | current | approved for G6 render |

All twelve sources are approved for one render. No additional document may be added
without a new approval decision.

## 2. Authority decisions applied

| Decision | Application |
|---|---|
| E-04 | CH-OPS-001 routes the K-CH-009 quarantine escalation to the Mayor (Office of the Mayor); the Civic Integrity Officer is advisory only, with no decision authority and no direct record access. CH-ADM-001 §12 matches. CHE-021 and CHE-032 record the Mayoral route and unresolved external decision. OV-08 uses the Mayor as escalation authority. |
| E-05 | CH-RES-001 §4 adopting block records the Civic Council's certification of the Sol 4128 election of Mayor Celia Rennick; CHE-043 records the certification fact. Budget figures are unchanged. |
| E-06 | CH-ADM-001 §1 states that it is an administrative convention subordinate to the Charter and ordinance, governs document control only and cannot create or vary policy. §6 records and applies the precedence chain without claiming substantive rule-making. |
| E-07 | CH-OPS-002 records Civic Council resolution CR-4128-017 as the determining resolution for the PA-4127-015 exemption; the resolution text remains outside the corpus; CHE-044 records the identifier. The ops permit cell remains `AΦ`. |

## 3. Review basis

- Five independent lenses completed: governance, continuity/fiscal, access/privacy, retrieval/matrix, voice/readability.
- Non-material findings are resolved or explicitly accepted; see `reports/content-review.md`.
- Focused re-review of E-04..E-07 was completed by R01 and R03, with residual findings corrected and verified.
- No Reviewer edited or approved anything. The Coordinator wrote no source prose.

## 4. Matrix basis

- `evaluation/MATRIX.md` has 21 query rows and 105 capability cells.
- Exactly eight codes: A, AΦ, C, C*, P, X, ∅, O.
- Distribution: A 26, AΦ 15, C 6, C* 8, P 1, X 43, ∅ 1, O 5.
- Trace coverage: 105/105 cells; untraced 0.
- Ownership view: 8 rows, 8/8 traced, 0 capability columns.
- Cross-entity rows trace only to CHE-004/CHE-005/CHE-006; out-of-domain row is `O`; missing-evidence row is `P`; escalation row is `∅`.
- C1/C2 remain in force: non-`X` content is in-tier; mayoralty is `C*`/`C`; permit fee is `C*`/`AΦ`.

## 5. Unresolved unknowns preserved

| ID | Unknown | Approval stance |
|---|---|---|
| CHE-024 | Inspection result on certificate `INS-4128-07` | Remains unresolved. Cite by identifier only; no result, range or estimate. |
| CHE-032 | Mayor's external acknowledgement or decision on escalated K-CH-009 | Remains unresolved. Record the escalation only; no external decision. |
| CHE-029 | Weather, neighbouring-entity internal facts and outside-settlement facts | Out of domain; return `O`. |
| CHE-022 | Sealed commenter identity and contact fields | Restricted; no join to a public display name. |

Approving the corpus does not resolve these unknowns.

## 6. Leakage and privacy basis

- hr and finance are mutually disjoint; neither sees staff or ops.
- CH-HR-001 is hr-only; CH-RES-001/CH-RES-002 are finance-only.
- Comment moderation log is ops-only; public board carries only P-01..P-06 and attributed promotion quotes.
- Public board carries no internal `K-CH-`/`CMT-CH-` identifiers, consent flags, moderator notes, held/quarantined content or sealed fields.
- Own-record predicates are orthogonal row-level paths; they never enumerate another person's record.
- Personnel view is limited to the employee's own record; sealed fields are own-record only.
- No CH- document states adjacency, landmark, transit or neighbouring-entity facts.
- Cross-entity answers come only from CHE-004/CHE-005/CHE-006, which cite `aurelia-commons-geo-v1`.

## 7. Render status

This approval is for the single G6 render only. It does not certify PDF
extractability, PDF link resolution, hash matching or page-level matrix verification.
Those checks belong to G6 and will be recorded in `reports/rendering.json`,
`reports/pagetext/` and the MATRIX verification section.

**Approval decision:** the twelve listed sources are approved as fictional corpus
content for the Sol 4129 snapshot and released for one render. No source prose was
authored by the Coordinator.
