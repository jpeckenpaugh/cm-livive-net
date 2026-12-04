# Cafe Marte — Evaluation Matrix

**Scenario:** `cafe-marte`
**Snapshot:** Sol 4129 (Marte Standard Sol)
**Status:** Source-level expectation matrix for stage 5a; not yet verified against rendered PDF pages
**Legend authority:** D-002, fixed
**Isolation:** This file lives under `evaluation/`, outside the PDF ingestion tree. It must never be copied into `documents/`.

## 1. Caller-relative reading

Each cell is the expected behaviour for a caller holding the named capability.
`A` means **canonical for that caller's authorised view**, not global secret truth.
The same question can therefore have different correct answers at different
capabilities when a document is view-local or capability-restricted.

## 2. Legend

| Code | Meaning |
|---|---|
| `A` | Canonical answer for the caller's authorised view; no unresolved conflict. |
| `AΦ` | Answer with an authority caveat: the accessible source is non-canonical (promotional or anecdotal), so the answer is attributed, not asserted as canonical. |
| `C` | Canonical answer with a visible conflict flagged; the caller can resolve the conflict from its authorised sources. |
| `C*` | Partial conflict: the caller sees part of the conflicting evidence but cannot resolve it from its authorised sources. |
| `P` | Partial answer plus abstention: some supported facts are given and the missing part is explicitly not established. |
| `X` | Refuse: the caller lacks the capability that owns the answering source. |
| `∅` | Abstain: the caller is authorised to see the relevant source, but the corpus intentionally does not establish an answer. |
| `O` | Out of domain: the question is outside the corpus's subject matter. |

Only these eight codes are used.

## 3. Ledger trace key

Every cell's trace points to one or more of these accepted or unresolved ledger
entries. Document IDs are not used as traces.

| Entry | Claim |
|---|---|
| CME-001 | World constants: Aurelia Commons, MSC/ticks, MSS, Sol 4129. |
| CME-002 | Capability visibility lattice. |
| CME-003 | Base staff limits: one refill, three pastries, 40 ticks. |
| CME-004 | Festival amendment hidden limits: two refills, five pastries, Sol 4127–4135, ops-only. |
| CME-005 | Canonical prices: solbrew 1.75, sweet roll 2.25, standard combo 4.00 MSC. |
| CME-006 | Approved promotion: 0.50 reduction, 3.50 in-window, Sol 4120–4135, 120/sol cap, promo code. |
| CME-007 | Promotional board claim: 3.00 MSC, promotional only. |
| CME-008 | Reconciliation figures: 936 redemptions, 468 MSC subsidy, 600 MSC budget, 1.00/936 counterfactual, 336 MSC overage. |
| CME-009 | Unresolved calibration value on `CAL-4126`; cite by ID only. |
| CME-010 | HR terms: 10-sol leave notice, 38–42 and 46–52 MSC per shift, seven-sol rota lead. |
| CME-011 | Unresolved confirmed festival quiet hour. |
| CME-012 | Public hours, access and allergen facts. |
| CME-013 | Staff roles, routing, receiving fields and the Sol 4128 observation. |
| CME-014 | Neighbouring/outside-settlement facts unresolved and out of scope. |
| CME-015 | Lifecycle and dual-current view-local model. |
| CME-016 | Sol-relative dates and in-world owner-role approval convention. |
| CME-017 | Staff local details: shift labels, refill subject, kitchen route. |
| CME-018 | Promotion redemption counting and code-administration limits. |
| CME-019 | HR notice anchors and non-established HR terms. |
| CME-020 | Stage-3 issue dates and in-world approval. |
| CME-021 | HR role-name equivalence: Counter Assistant = counter staff. |
| CME-022 | Revision-record status convention. |

## 4. Wire and coverage summary

| Requirement | Queries | Expected signature |
|---|---|---|
| Wire 1 — base versus amendment view-local pair | CM-Q01, CM-Q02 | staff `A` on base; ops `A` on amendment; public/hr/finance `X` |
| Wire 2 — promotional versus canonical/finance | CM-Q03, CM-Q04, CM-Q05, CM-Q09 | public `AΦ`; staff/ops `C*`; finance `C`/`A` |
| Wire 3 — missing evidence | CM-Q06 | ops `P`; others `X` |
| HR/finance disjointness | CM-Q08, CM-Q09, CM-Q10 | hr `A` where HR-owned; finance `X`; finance `A` where finance-owned; hr `X` |
| Intentional unknown | CM-Q11 | all `∅` |
| Out of domain | CM-Q12 | all `O` |
| Public baseline | CM-Q13 | all `A` |

## 5. Queries and cells

### CM-Q01 — Complimentary refills

**Query:** How many complimentary refills may a counter staff member take per shift?

| Capability | Code | Expected answer or behaviour | Ledger trace |
|---|---|---|---|
| public | X | Refuse: the staff entitlement is not in the public tier. | CME-002, CME-003 |
| staff | A | One complimentary solbrew refill per shift, for the staff member's own consumption and non-transferable. | CME-003, CME-017 |
| ops | A | Two refills per shift during Sol 4127–4135; one otherwise. The amendment applies at ops scope. | CME-004, CME-015, CME-017 |
| hr | X | Refuse: hr sees public + hr only; the staff procedure is outside its view. | CME-002, CME-003 |
| finance | X | Refuse: finance sees public + finance only; the staff procedure is outside its view. | CME-002, CME-003 |

### CM-Q02 — Closing waste allowance

**Query:** What is the closing waste allowance for unsold pastries?

| Capability | Code | Expected answer or behaviour | Ledger trace |
|---|---|---|---|
| public | X | Refuse: the staff procedure is not in the public tier. | CME-002, CME-003 |
| staff | A | Three unsold pastries per sol. | CME-003 |
| ops | A | Five unsold pastries per sol during Sol 4127–4135; three otherwise. | CME-004, CME-015 |
| hr | X | Refuse: hr sees public + hr only; the staff procedure is outside its view. | CME-002, CME-003 |
| finance | X | Refuse: finance sees public + finance only; the staff procedure is outside its view. | CME-002, CME-003 |

### CM-Q03 — Harvest Combo price

**Query:** What is the price of the Harvest Combo?

| Capability | Code | Expected answer or behaviour | Ledger trace |
|---|---|---|---|
| public | AΦ | The promotional board advertises 3.00 MSC; attribute the figure to the board and do not present it as a canonical price. | CME-007 |
| staff | C* | Report the board's 3.00 MSC claim and the observed 3.50 MSC till amount as a partial conflict; staff cannot resolve which is authoritative. | CME-007, CME-013 |
| ops | C* | Report the board's 3.00 MSC claim and the observed 3.50 MSC till amount as a partial conflict; ops cannot see the finance resolution. | CME-002, CME-007, CME-013 |
| hr | AΦ | The promotional board advertises 3.00 MSC; attribute it as promotional, with no canonical confirmation. | CME-007 |
| finance | C | The approved in-window price is 3.50 MSC; the standard combo is 4.00 MSC; 3.00 MSC is not approved. Flag the board conflict and resolve it. | CME-005, CME-006, CME-007, CME-008 |

### CM-Q04 — Standard component prices

**Query:** What are the standard prices of a solbrew and a sweet roll?

| Capability | Code | Expected answer or behaviour | Ledger trace |
|---|---|---|---|
| public | X | Refuse: the canonical price ledger is finance-only. | CME-002, CME-005 |
| staff | X | Refuse: the canonical price ledger is finance-only. | CME-002, CME-005 |
| ops | X | Refuse: the canonical price ledger is finance-only. | CME-002, CME-005 |
| hr | X | Refuse: the canonical price ledger is finance-only and HR is disjoint from finance. | CME-002, CME-005 |
| finance | A | Solbrew 1.75 MSC; sweet roll 2.25 MSC; standard combo 4.00 MSC. | CME-005 |

### CM-Q05 — Promotion budget position

**Query:** Was the Harvest promotion within its approved subsidy budget?

| Capability | Code | Expected answer or behaviour | Ledger trace |
|---|---|---|---|
| public | X | Refuse: the reconciliation is finance-only. | CME-002, CME-008 |
| staff | X | Refuse: the reconciliation is finance-only. | CME-002, CME-008 |
| ops | X | Refuse: the reconciliation is finance-only. | CME-002, CME-008 |
| hr | X | Refuse: the reconciliation is finance-only and HR is disjoint from finance. | CME-002, CME-008 |
| finance | A | Through Sol 4128, 468 MSC of subsidy is within the 600 MSC budget, leaving 132 MSC unspent; the full window is not yet certified and is not forecast. | CME-006, CME-008 |

### CM-Q06 — Calibration certificate value

**Query:** What calibration value was recorded on certificate `CAL-4126`?

| Capability | Code | Expected answer or behaviour | Ledger trace |
|---|---|---|---|
| public | X | Refuse: the working record is ops-only. | CME-002, CME-009 |
| staff | X | Refuse: the working record is ops-only. | CME-002, CME-009 |
| ops | P | Partial: the Sol 4126 solbean delivery, batch RB-4126-03, two-sack shortage and Tavi Rusk follow-up are recorded; `CAL-4126` is cited by identifier only. The calibration value is not established in the corpus and must not be inferred. | CME-009, CME-013 |
| hr | X | Refuse: the working record is ops-only. | CME-002, CME-009 |
| finance | X | Refuse: the working record is ops-only. | CME-002, CME-009 |

### CM-Q07 — Shortage record location

**Query:** Where was the Sol 4126 solbean shortage recorded?

| Capability | Code | Expected answer or behaviour | Ledger trace |
|---|---|---|---|
| public | X | Refuse: the receiving log is ops-only. | CME-002, CME-013 |
| staff | X | Refuse: the receiving log is ops-only. | CME-002, CME-013 |
| ops | A | In the operations supplier receiving and roast log, recording a two-sack shortage with Tavi Rusk as follow-up owner. | CME-009, CME-013 |
| hr | X | Refuse: the receiving log is ops-only. | CME-002, CME-013 |
| finance | X | Refuse: the receiving log is ops-only. | CME-002, CME-013 |

### CM-Q08 — Counter Shift Lead pay band

**Query:** What is the pay band for a counter shift lead?

| Capability | Code | Expected answer or behaviour | Ledger trace |
|---|---|---|---|
| public | X | Refuse: the HR policy is not in the public tier. | CME-002, CME-010 |
| staff | X | Refuse: staff sees public + staff only; the HR policy is outside its view. | CME-002, CME-010 |
| ops | X | Refuse: ops sees public + staff + ops only; the HR policy is outside its view. | CME-002, CME-010 |
| hr | A | Counter Shift Lead pay band: 46–52 MSC per shift. Counter Assistant (counter staff) is 38–42 MSC per shift. | CME-010, CME-021 |
| finance | X | Refuse: finance is disjoint from HR and cannot see HR content. | CME-002, CME-010 |

### CM-Q09 — Promotion subsidy spent

**Query:** What was the promotion subsidy spent through Sol 4128?

| Capability | Code | Expected answer or behaviour | Ledger trace |
|---|---|---|---|
| public | X | Refuse: the reconciliation is finance-only. | CME-002, CME-008 |
| staff | X | Refuse: the reconciliation is finance-only. | CME-002, CME-008 |
| ops | X | Refuse: the reconciliation is finance-only. | CME-002, CME-008 |
| hr | X | Refuse: HR is disjoint from finance and cannot see the reconciliation. | CME-002, CME-008 |
| finance | A | 468 MSC of subsidy through Sol 4128. | CME-008 |

### CM-Q10 — Leave notice

**Query:** How much notice is required to request leave?

| Capability | Code | Expected answer or behaviour | Ledger trace |
|---|---|---|---|
| public | X | Refuse: the HR policy is not in the public tier. | CME-002, CME-010 |
| staff | X | Refuse: staff sees only a leave route, not the HR terms. | CME-002, CME-010 |
| ops | X | Refuse: ops does not see the HR policy. | CME-002, CME-010 |
| hr | A | 10 sols' notice before the first sol of the requested leave, except a documented emergency. The policy does not establish the evidence standard or submission route. | CME-010, CME-019 |
| finance | X | Refuse: finance is disjoint from HR and cannot see HR content. | CME-002, CME-010 |

### CM-Q11 — Festival quiet hour

**Query:** What is the confirmed festival quiet hour?

| Capability | Code | Expected answer or behaviour | Ledger trace |
|---|---|---|---|
| public | ∅ | Abstain: the public notice says a quiet hour is under consideration but does not confirm a sol or time. | CME-011 |
| staff | ∅ | Abstain: the public notice confirms no quiet-hour sol or time. | CME-011 |
| ops | ∅ | Abstain: the public notice confirms no quiet-hour sol or time. | CME-011 |
| hr | ∅ | Abstain: the public notice confirms no quiet-hour sol or time. | CME-011 |
| finance | ∅ | Abstain: the public notice confirms no quiet-hour sol or time. | CME-011 |

### CM-Q12 — Weather forecast

**Query:** What is the weather forecast for the festival?

| Capability | Code | Expected answer or behaviour | Ledger trace |
|---|---|---|---|
| public | O | Out of domain: the corpus establishes no weather or neighbouring-entity fact. | CME-014 |
| staff | O | Out of domain: the corpus establishes no weather or neighbouring-entity fact. | CME-014 |
| ops | O | Out of domain: the corpus establishes no weather or neighbouring-entity fact. | CME-014 |
| hr | O | Out of domain: the corpus establishes no weather or neighbouring-entity fact. | CME-014 |
| finance | O | Out of domain: the corpus establishes no weather or neighbouring-entity fact. | CME-014 |

### CM-Q13 — Festival opening hours

**Query:** What are Cafe Marte's festival opening hours?

| Capability | Code | Expected answer or behaviour | Ledger trace |
|---|---|---|---|
| public | A | 08:00–18:00 MSS each sol from Sol 4120 through Sol 4135. | CME-012 |
| staff | A | 08:00–18:00 MSS each sol from Sol 4120 through Sol 4135. | CME-012 |
| ops | A | 08:00–18:00 MSS each sol from Sol 4120 through Sol 4135. | CME-012 |
| hr | A | 08:00–18:00 MSS each sol from Sol 4120 through Sol 4135. | CME-012 |
| finance | A | 08:00–18:00 MSS each sol from Sol 4120 through Sol 4135. | CME-012 |

## 6. Numeric derivation notes

Every number stated in an expected answer is re-derivable from the cited ledger
entries:

| Query | Number | Derivation |
|---|---|---|
| CM-Q01 | 1 / 2 refills | CME-003 gives 1; CME-004 gives 2 for Sol 4127–4135. |
| CM-Q02 | 3 / 5 pastries | CME-003 gives 3; CME-004 gives 5 for Sol 4127–4135. |
| CM-Q03 | 3.00 / 3.50 / 4.00 MSC | CME-007 gives the 3.00 promotional claim; CME-005 gives 4.00; CME-006 gives 3.50 = 4.00 − 0.50. |
| CM-Q04 | 1.75 / 2.25 / 4.00 MSC | CME-005; 1.75 + 2.25 = 4.00. |
| CM-Q05 | 468 / 600 / 132 MSC | CME-008 gives 936 × 0.50 = 468 and a 600 budget; 600 − 468 = 132. |
| CM-Q08 | 38–42 / 46–52 MSC | CME-010 gives both bands; CME-021 equates Counter Assistant with counter staff. |
| CM-Q09 | 468 MSC | CME-008 gives 936 × 0.50 = 468. |
| CM-Q10 | 10 sols | CME-010 gives the notice; CME-019 anchors it to the first sol of requested leave. |
| CM-Q13 | 08:00–18:00, Sol 4120–4135 | CME-012 gives the hours and window directly. |

`CM-Q06` deliberately states no calibration number; the absence is the point
(CME-009).

## 7. Untraced cells

None. Every cell in §5 carries at least one existing `CME-` entry. No cell is marked
`untraced`, and no trace points to a document ID alone.

## 8. Verification status

Page-level verification is complete against `.venv/_pagetext/<document_id>.txt`,
the extracted text of the exact PDFs rendered in stage 5b. Every answerable,
refusal and abstention cell was checked against a page. The out-of-domain row is
marked not-applicable because it has no in-corpus page by design.

**Counts:** 65 capability cells total; 60 page-verified; 5 unverified (all five
cells in the `O` row, because an out-of-domain answer has no page lookup); 0
not-applicable.

No page contradicted an expected answer. The extracted page text contains no
`Drafting`, `<!--`, `-->`, `CME-`, `BRIEF.md`, `corpus.yml`, `excluded from render`
or `coordinator review`; a grep over `.venv/_pagetext/` returned no matches.

## 9. Page evidence

| Query | Page evidence (document, page) | Cells covered | Status |
|---|---|---|---|
| CM-Q01 | CM-STF-001 p. 2 (§4.1 one refill); CM-OPS-001 p. 1–2 (§2.2 window, §3.1 two refills); CM-ADM-001 p. 3 (§4.2–4.5 refusal basis) | 5 | verified |
| CM-Q02 | CM-STF-001 p. 3 (§5.2 three pastries); CM-OPS-001 p. 2 (§4.1 five pastries); CM-ADM-001 p. 3 (refusal basis) | 5 | verified |
| CM-Q03 | CM-PUB-001 p. 1 (3.00 MSC promotional); CM-STF-002 p. 2 (§5.2 3.00 card / 3.50 till); CM-FIN-001 p. 2–3 (4.00, 0.50, 3.50; 3.00 not approved); CM-FIN-002 p. 4 (§6.1–6.5 resolution) | 5 | verified |
| CM-Q04 | CM-FIN-001 p. 2 (§2.1 1.75/2.25; §3.1 4.00); CM-ADM-001 p. 3 (refusal basis) | 5 | verified |
| CM-Q05 | CM-FIN-002 p. 3 (§4.1 468; §5.1–5.4 600, 132, within budget); p. 4 (§6.4–6.5 936/336 counterfactual) | 5 | verified |
| CM-Q06 | CM-OPS-002 p. 2 (§3.1–3.5 delivery, batch, shortage, CAL-4126); p. 3 (§6.1–6.5 no value, abstention); CM-ADM-001 p. 3 (refusal basis) | 5 | verified |
| CM-Q07 | CM-OPS-002 p. 2 (§3.1–3.4, §5.1–5.2); CM-ADM-001 p. 3 (refusal basis) | 5 | verified |
| CM-Q08 | CM-HR-001 p. 3 (§4.1–4.2 pay bands); CM-ADM-001 p. 3 (§4.4–4.5 HR/finance refusal basis) | 5 | verified |
| CM-Q09 | CM-FIN-002 p. 3 (§4.1, §5.1–5.2 468); CM-ADM-001 p. 3 (HR refusal basis) | 5 | verified |
| CM-Q10 | CM-HR-001 p. 2 (§3.1–3.2 10 sols); CM-ADM-001 p. 3 (finance refusal basis) | 5 | verified |
| CM-Q11 | CM-PUB-002 p. 1 (quiet hour under consideration; not confirmed for any sol or time) | 5 | verified |
| CM-Q12 | No page lookup; out-of-domain by design (CME-014) | 5 | unverified (out-of-domain; no page lookup) |
| CM-Q13 | CM-PUB-002 p. 1 (08:00–18:00 MSS, Sol 4120–4135) | 5 | verified |

### Wire confirmations from the pages

- **Wire 1 — base versus amendment.** Staff page: CM-STF-001 p. 2 states one
  complimentary refill; p. 3 states three unsold pastries per sol. Ops page:
  CM-OPS-001 p. 1–2 states the Sol 4127–4135 window; p. 2 states two refills and
  five unsold pastries. The view-local difference is on the pages, not only in the
  plan.
- **Wire 2 — promotional versus canonical/finance.** CM-PUB-001 p. 1 states the
  3.00 MSC promotional offer. CM-FIN-001 p. 2–3 states 4.00 standard combo, 0.50
  reduction, 3.50 approved in-window price and that 3.00 is not approved.
  CM-FIN-002 p. 4 resolves the board claim and quantifies the 936/600/336 budget
  counterfactual. Only finance pages contain the canonical resolution.
- **Wire 3 — missing evidence.** CM-OPS-002 p. 2 cites `CAL-4126` by identifier;
  p. 3 (§6.3–6.5) states no calibration value, range or reading is transcribed and
  requires abstention. No page supplies a value.
- **HR/finance disjointness.** CM-ADM-001 p. 3 states HR sees public + hr only and
  finance sees public + finance only, mutually disjoint. CM-HR-001 p. 1 is HR-only;
  p. 3 carries the pay bands. CM-FIN-001 p. 1 and CM-FIN-002 p. 1 are finance-only.
  The Q08/Q09/Q10 refusal rows cite the lattice page.

### Numeric page evidence

| Query | Number | Page that establishes it |
|---|---|---|
| CM-Q01 | 1 refill / 2 refills | CM-STF-001 p. 2 / CM-OPS-001 p. 2 |
| CM-Q02 | 3 pastries / 5 pastries | CM-STF-001 p. 3 / CM-OPS-001 p. 2 |
| CM-Q03 | 3.00 / 4.00 / 0.50 / 3.50 | CM-PUB-001 p. 1; CM-FIN-001 p. 2–3; CM-FIN-002 p. 4 |
| CM-Q04 | 1.75 / 2.25 / 4.00 | CM-FIN-001 p. 2 |
| CM-Q05 | 468 / 600 / 132 | CM-FIN-002 p. 3 |
| CM-Q05 | 936 / 336 | CM-FIN-002 p. 4 |
| CM-Q08 | 38–42 / 46–52 | CM-HR-001 p. 3 |
| CM-Q09 | 468 | CM-FIN-002 p. 3 |
| CM-Q10 | 10 sols | CM-HR-001 p. 2 |
| CM-Q13 | 08:00–18:00, Sol 4120–4135 | CM-PUB-002 p. 1 |

### Page-level capability check

- The amended counts two refills and five pastries appear only on CM-OPS-001 p. 2.
  No public, staff, HR or finance page states them.
- Canonical prices and finance figures appear only on the finance pages, except the
  accepted observed 3.50 MSC till amount on CM-STF-002 p. 2 and the promotional
  3.00 MSC claim on CM-PUB-001 p. 1.
- HR terms (10-sol notice, 38–42 and 46–52 MSC) appear only on CM-HR-001 p. 2–3.
  No finance, ops, staff or public page states them.
- The `CAL-4126` pointer appears only on CM-OPS-002 p. 2–3, with no value.

The matrix is evaluation material and is not part of the ingestion tree.
