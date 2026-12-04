# Aurelia Public Library — Progress Log

**Scenario:** `aurelia-library`
**Coordinator:** Primary Coordinator, assignment A-001
**Snapshot:** Sol 4129
**Current stop:** Stage 5b complete; awaiting G6 resolution
**Status:** Stages 1–5b complete. 12 sources rendered, hashes recorded, index generated, page text extracted, 85/85 matrix cells verified. No approval of render beyond the recorded evidence.

> Coordinator report. Not source prose, not the approval record, not a rendering report.

## 1. Stage status

| Stage | Scope | Status | Gate |
|---|---|---|---|
| 1 Foundation | PL-ADM-001 + plan set | complete | G2 passed |
| 2 Core | PL-PUB-001/002/003, PL-STF-001, PL-HR-001, PL-FIN-001 | complete | G3 passed |
| 3 Dependents | PL-OPS-001/002/003/004, PL-FIN-002 | complete | G3 passed |
| 4 Review | four lenses | complete | G4 passed |
| 5a Approval + matrix | 12 sources approved; MATRIX.md built | complete | G5 passed |
| 5b Render | one render, 12 PDFs, page text, matrix verification | complete | G6 requested |

## 2. Documents

| ID | Title | Access | Authority | Author | State |
|---|---|---|---|---|---|
| PL-ADM-001 | Document Control, Access, Records and Ownership Convention | staff | canonical | EMP-PL-001 | reviewed |
| PL-PUB-001 | Public Catalog and Collection Guide | public | canonical | EMP-PL-002 | reviewed |
| PL-PUB-002 | Membership, Loan and Hold Policy | public | canonical | EMP-PL-002 | reviewed |
| PL-PUB-003 | Patron Comment Board and Reading-Season Notice | public | promotional | EMP-PL-005 | reviewed |
| PL-STF-001 | Circulation Desk and Shelf Maintenance Procedure | staff | canonical | EMP-PL-003 | reviewed |
| PL-HR-001 | Staffing, Rota and Personnel Records Policy | hr | canonical | EMP-PL-006 | reviewed |
| PL-FIN-001 | Acquisitions, Fines and Amnesty Ledger | finance | canonical | EMP-PL-007 | reviewed |
| PL-OPS-001 | Item Register and Circulation Log | ops | canonical | EMP-PL-003 | reviewed |
| PL-OPS-002 | Shelf Audit and Circulation Reconciliation | ops | derived | EMP-PL-003 | reviewed |
| PL-OPS-003 | High-Demand Loan Period Amendment | ops | canonical | EMP-PL-004 | reviewed |
| PL-OPS-004 | Comment Moderation and Consent Log | ops | anecdotal | EMP-PL-005 | reviewed |
| PL-FIN-002 | Reading-Season Fine-Free Reconciliation | finance | derived | EMP-PL-007 | reviewed |

## 3. Author assignments

| Assignment | Author | Documents | Session ID |
|---|---|---|---|
| A-002 | Irena Vale (EMP-PL-001) | PL-ADM-001 | `ses_dbf8b639effekdQqtUic4mvHnL` |
| A-003 | Marrow Quist (EMP-PL-002) | PL-PUB-001, PL-PUB-002 | `ses_dbf845c37ffepEpblwPxzo6WQL` |
| A-004 | Tamsin Roke (EMP-PL-003) | PL-STF-001 | `ses_dbf845c36ffe7hnxYDVHYIwKAT` |
| A-005 | Sable Wynn (EMP-PL-005) | PL-PUB-003 | `ses_dbf845c2bffeM14q35BeOivf2U` |
| A-006 | Delia Marsh (EMP-PL-006) | PL-HR-001 | `ses_dbf845c2affeUB8mQlcxNNLPFq` |
| A-007 | Corin Ashe (EMP-PL-007) | PL-FIN-001 | `ses_dbf845c29ffe8Oix6Ua4I0Uxwr` |
| A-008 | Tamsin Roke (EMP-PL-003) | PL-OPS-001, PL-OPS-002 | `ses_dbf7e8cb1ffepoH7HmhNJR7J4a` |
| A-009 | Oren Vail (EMP-PL-004) | PL-OPS-003 | `ses_dbf7e8cafffesiIvgeE7Mc2UNl` |
| A-010 | Sable Wynn (EMP-PL-005) | PL-OPS-004 | `ses_dbf7e8ca1ffet63eNyYG7kYUs2` |
| A-011 | Corin Ashe (EMP-PL-007) | PL-FIN-002 | `ses_dbf7e8ca0ffeO4UEYJO8H8mzUI` |

## 4. Reviewers

| Assignment | Lens | Session ID |
|---|---|---|
| A-012 | Domain and library records | `ses_dbf77ecc0ffeKz7cj592wZbPKT` |
| A-013 | Continuity, precedence and item-state machine | `ses_dbf77ecc0ffd68r35HOv06LXAc` |
| A-014 | Access, privacy, ownership and quarantine | `ses_dbf77ecbfffezSKjCjGn9z1H17` |
| A-015 | Comment lifecycle, RAG answerability and style | `ses_dbf77ecbeffeogSEB6Kjm7reRf` |

Findings and dispositions are in `reports/content-review.md`. No Reviewer edited or
approved; no Author reviewed its own document.

## 5. Ledger state

`fact-ledger.yaml` has 36 accepted/unresolved entries (PLE-001..PLE-036). Registry-derived
PLE-001, PLE-022, PLE-023 and PLE-024 remain unchanged and verbatim against
`aurelia-commons-geo-v1`. E-01 is recorded with `authority: authority`.

## 6. Next stop

G6 verification by the Hypervisor: confirm hashes against disk, page counts, index links,
page-verification coverage and the lowering-readiness note. No further stage is released.
