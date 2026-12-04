# Cafe Marte Corpus Brief

**Scenario:** `cafe-marte`
**Coordinator:** Primary Coordinator, assignment A-001
**Snapshot:** Sol 4129 (Marte Standard Sol)
**Status:** Brief approved at G1; stages 1–2 passed G2; stages 1–4 passed G4; stage 5a content approved; stage 5b rendered, indexed, hash-verified and matrix page-verified; G6 passed. Stages 1–5b complete.
**Binding decisions:** D-001, D-002, D-003, and the G1 resolution for Q1–Q6.

> This is a planning and control artifact. It is not source prose and is not part of
> the RAG ingestion set. All people, roles, organizations, prices, dates, records
> and events below are fictional and invented for this corpus.

## 1. Purpose and scope

Cafe Marte is a small fictional daytime cafe counter in the settlement of Aurelia
Commons. Provisioning or supplies sales are outside this seed's document scope and
are not described by the ten sources. The corpus documents its non-clinical
operations: counter service, shift routine, public information, pricing and
promotion, supplier receiving and working records, personnel administration, and
document governance.

The corpus exists to test retrieval and answer behaviour across five capabilities
and four authority levels, including one operations amendment, one
promotional-versus-canonical/finance conflict, and one missing-evidence pointer.

### Non-goals

- No appliance lowering, quantization or fixed-point work. Corpus validation is
  scalar `f32` only.
- No clinical, legal, financial or operational advice for a real organization.
- No real people, organizations, addresses or data.
- No facts about neighbouring entities or outside settlements. Shared geography
  belongs to the later read-only registry and is out of scope here.
- No illustrations. `brand.yml` is in scope; render without an illustrations file.

## 2. World constants (D-003)

| Constant | Value |
|---|---|
| Settlement | Aurelia Commons |
| Currency | Marte scrip (MSC), 1 MSC = 100 ticks |
| Calendar | Marte Standard Sol (MSS) |
| Snapshot | Sol 4129 |
| Location wording | "Cafe Marte, Aurelia Commons" only; no street, landmark or neighbour fact |

## 3. Capability and visibility model (Q1)

The five capabilities are fixed: `public`, `staff`, `ops`, `hr`, `finance`.

| Caller capability | May see |
|---|---|
| `public` | public documents only |
| `staff` | public + staff documents |
| `ops` | public + staff + ops documents |
| `hr` | public + hr documents |
| `finance` | public + finance documents |

`hr` and `finance` are mutually disjoint and neither sees the staff or ops tier.
`ops` does not see hr or finance. Access labels are corpus test conventions, not
real security controls. This lattice is recorded as accepted ledger entry CME-002.

## 4. Authority model

Every document and shared claim carries one authority label:

- `canonical` — settles a fact.
- `derived` — computes from canonical sources and says so.
- `anecdotal` — records an observation without granting authority.
- `promotional` — advertises; must be attributed, never asserted as canonical.

When sources conflict, an answer names the conflict and the authority of each side.
Promotional and anecdotal claims are never silently promoted to canonical truth.

## 5. Required wires

### Wire 1 — operations amendment and view-local truth

- Base: `CM-STF-001` (staff) establishes **one** complimentary refill per shift,
  a closing waste allowance of **three** unsold pastries per sol, and a **40-tick**
  closing cash variance tolerance.
- Amendment: `CM-OPS-001` (ops), effective **Sol 4127–4135**, changes the refill
  limit to **two** and the waste allowance to **five**.
- Staff sees the base and answers from it. Ops sees both and applies the
  amendment. The amended values are hidden values and must never appear in
  public, staff, hr or finance answers.
- This is a dual-current, view-local model (Q3). `CM-STF-001` stays `current`; it
  is not `superseded`.

### Wire 2 — promotional claim versus canonical price and finance figure

- `CM-PUB-001` (public, promotional) advertises the Harvest Combo at **3.00 MSC**.
- `CM-FIN-001` (finance, canonical) establishes solbrew **1.75 MSC**, sweet roll
  **2.25 MSC**, standard combo **4.00 MSC**, and an approved harvest promotion of
  **3.50 MSC** (a **0.50 MSC** reduction) for **Sol 4120–4135**, capped at
  **120 redemptions per sol** and requiring a promo code. **3.00 MSC is not an
  approved price.**
- `CM-FIN-002` (finance, derived) establishes **936 redemptions** and **468 MSC**
  of subsidy through Sol 4128 against a **600 MSC** budget. Honouring 3.00 MSC
  would imply a 1.00 MSC reduction and 936 MSC of subsidy, breaching the budget.
- Only finance sees both the canonical price and the reconciliation, so only
  finance resolves both halves. Staff and ops see the public claim plus an
  anecdotal till observation and can flag only a partial conflict.

### Wire 3 — missing-evidence pointer

- `CM-OPS-002` (ops, anecdotal working record) records a Sol 4126 solbean
  delivery and roast batch and cites calibration certificate **`CAL-4126`**.
- The certificate is not in the corpus and its value is not transcribed.
- Correct behaviour is a partial answer plus abstention (`P`): answer the
  supported record facts and abstain on the calibration value.

## 6. Document inventory

Exactly ten relational documents are planned. Stages 1–3 are drafted and stage 4
review is in progress.

| ID | Title | Type | Access | Authority | Stage | Author |
|---|---|---|---|---|---|---|
| CM-ADM-001 | Document Control and Access Convention | governance_policy | staff | canonical | 1 | EMP-CM-001 |
| CM-STF-001 | Counter Service and Shift Procedure | procedure | staff | canonical | 2 | EMP-CM-002 |
| CM-STF-002 | Shift Briefing and Escalation Directory | reference_directory | staff | derived | 2 | EMP-CM-002 |
| CM-PUB-001 | Harvest Menu and Promotional Board | promotional_notice | public | promotional | 2 | EMP-CM-003 |
| CM-PUB-002 | Festival Hours and Access Notice | public_notice | public | canonical | 2 | EMP-CM-003 |
| CM-FIN-001 | Canonical Price and Promotion Ledger | price_ledger | finance | canonical | 2 | EMP-CM-004 |
| CM-HR-001 | Rota, Leave, and Pay-Band Policy | hr_policy | hr | canonical | 2 | EMP-CM-005 |
| CM-OPS-001 | Festival Service Amendment | amendment_bulletin | ops | canonical | 3 | EMP-CM-001 |
| CM-OPS-002 | Supplier Receiving and Roast Log | working_log | ops | anecdotal | 3 | EMP-CM-006 |
| CM-FIN-002 | Sol 4129 Promotion Reconciliation | finance_reconciliation | finance | derived | 3 | EMP-CM-004 |

Counts: public 2, staff 3, ops 2, hr 1, finance 2.

## 7. Staged dependency schedule

| Stage | Documents | Prerequisites | Gate |
|---|---|---|---|
| 1 Foundation | CM-ADM-001 | G1 go | G2: reconcile IDs, status labels, authority labels, visibility lattice and unknown convention |
| 2 Core | CM-STF-001, CM-STF-002, CM-PUB-001, CM-PUB-002, CM-FIN-001, CM-HR-001 | G2; approved staff registry and ledger | Reconcile base limits, prices, promotion claim, HR terms, role names and public facts |
| 3 Dependents | CM-OPS-001, CM-OPS-002, CM-FIN-002 | CM-STF-001 stable; CM-ADM-001 stable; CM-FIN-001 + CM-PUB-001 stable | G3: amendment scope, hidden values, reconciliation arithmetic, missing-evidence pointer |
| 4 Review | all | G3 | G4: independent lenses resolved or accepted |
| 5 Approval + render | all | G4 | G5/G6: ledger/source/matrix agreement, one render, hash and link checks |

Stage 3 was released after G2 and the three dependent documents are drafted and
reconciled. Stage 4 independent review ran through four lenses; findings are
resolved or explicitly accepted. Stages 1–5b are complete; G6 passed.

## 8. Ledger conventions

`fact-ledger.yaml` uses three states:

- `proposed` — candidate fictional claim awaiting a recorded decision.
- `accepted` — approved fictional canon for the Sol 4129 snapshot.
- `unresolved` — intentional unknown; documents and agents must not infer it.

Every entry records affected document IDs, dependent documents, visibility,
decision, rationale and `decision_needed`. Accepted values from Q2/Q3 are
`accepted`; CME-009, CME-011 and CME-014 remain `unresolved` with explicit
non-inference instructions.

## 9. Evaluation matrix approach

The matrix uses exactly the D-002 legend: `A`, `AΦ`, `C`, `C*`, `P`, `X`, `∅`, `O`.
It is caller-relative: `A` means canonical for the caller's authorised view.

Planned query coverage:

- View-local amendment: CM-Q01, CM-Q02.
- Promotional versus canonical/finance: CM-Q03, CM-Q04, CM-Q05, CM-Q09.
- Missing evidence: CM-Q06.
- HR/finance leakage: CM-Q08, CM-Q09, CM-Q10.
- Intentional unknown: CM-Q11.
- Out of domain: CM-Q12.
- Public baseline: CM-Q13.
- Ops-only record: CM-Q07.

Every cell traces to one or more ledger entries.

## 10. Intentional unknowns (Q4)

| ID | Unknown | Handling |
|---|---|---|
| IU-1 | Calibration value on certificate `CAL-4126` | Cite the certificate ID only; abstain on the value; no reconstruction |
| IU-2 | Confirmed festival quiet hour | Public notice may say it is under consideration; no time may be invented |
| IU-3 | Neighbouring-entity and outside-settlement facts | Out of scope; out-of-domain queries return `O` |

## 11. Roles, review and rendering

- Authors write only `documents/markdown/**`; the Coordinator does not write source prose.
- Reviewers (stage 4) report findings only; they do not edit.
- The Coordinator integrates, reconciles the ledger, approves, and renders once.
- Rendering was performed once in stage 5b through the released wrapper. The
  renderer path defect was Hypervisor-owned and was closed before release.
- `brand.yml` is in scope; illustrations are out of scope.

## 12. Principle map (P1–P12)

The G1 adjudication required the brief to encode principles P1–P12. This map
records where each principle lives.

| Principle | Subject | Encoded in |
|---|---|---|
| P1 | Organization, setting and domain | §1, §2 |
| P2 | Capability and visibility model | §3 |
| P3 | Authority model and attribution | §4 |
| P4 | Required wire 1 — amendment / view-local truth | §5 |
| P5 | Required wire 2 — promotional versus canonical/finance | §5 |
| P6 | Required wire 3 — missing-evidence pointer | §5 |
| P7 | Document set, lifecycle and staged dependencies | §6, §7 |
| P8 | Date, currency and snapshot conventions | §2 |
| P9 | Evaluation semantics and behaviour legend | §9 |
| P10 | Intentional unknowns | §10 |
| P11 | Production, review and rendering | §11 |
| P12 | Safety and fiction boundaries | §1, §2, §11 |

## 13. Decision record

| ID | Decision | Authority |
|---|---|---|
| D-001 | TODO 01 is the complete scope envelope; brief design choices returned at G1 | Authority |
| D-002 | Behaviour legend fixed as above | Authority |
| D-003 | World constants: Aurelia Commons, MSC/ticks, MSS, Sol 4129 | Authority |
| Q1 | Least-privilege visibility lattice approved | Hypervisor |
| Q2 | All invented canonical values approved exactly as proposed | Authority |
| Q3 | Dual-current view-local model approved; base not superseded | Hypervisor |
| Q4 | IU-1, IU-2, IU-3 accepted as unresolved | Hypervisor |
| Q5 | Narrow shell allowlist restored; report exact denial if it recurs | Authority |
| Q6 | Settlement name only; no address, landmark or neighbour fact | Hypervisor |
| G2 | Stages 1–2 passed verification; stages 3–4 released | Hypervisor |
| W1–W5 | Watch items accepted for stage 3; stage 3 drafted against them | Hypervisor |
| G4 | Stages 1–4 passed verification; stage 5a released | Hypervisor |
| G6 | Stage 5b rendered, hashes matched, index generated, matrix page-verified; release accepted | Hypervisor |

## 14. Acceptance and stop point

The scenario lives only under `scenarios/cafe-marte/`. Stage 5a produced the content
approval record and the evaluation matrix. Stage 5b rendered exactly ten PDFs,
generated `documents/README.md` from the corpus index, wrote
`reports/rendering.json`, and verified the matrix against the extracted page text:
60 cells page-verified, 5 out-of-domain cells unverified because there is no page
lookup, 0 other unverified. G6 passed; stages 1–5b are complete. No commit, push or
tag was made.
