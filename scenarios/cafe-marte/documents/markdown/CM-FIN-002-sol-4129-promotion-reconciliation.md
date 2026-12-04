---
document_id: CM-FIN-002
title: Sol 4129 Promotion Reconciliation
document_type: finance_reconciliation
department: Finance
site_scope: cafe_wide
owner_role: Finance Steward
author: Nessa Quill
author_employee_id: EMP-CM-004
intended_audience: "Finance capability"
access_scope: finance
authority: derived
status: current
version: "1.0"
issued_date: "Sol 4129"
approval_date: "Sol 4129"
approved_by: "Finance Steward"
effective_date: "Sol 4129"
review_date: "Sol 4189"
relationships:
  - type: references
    document_id: CM-FIN-001
    scope: Approved prices and promotion terms
  - type: references
    document_id: CM-PUB-001
    scope: Promotional 3.00 MSC claim being reconciled
  - type: governed_by
    document_id: CM-ADM-001
    scope: Status, authority and access conventions
---

# Sol 4129 Promotion Reconciliation

> **Fiction notice.** Cafe Marte, Aurelia Commons, its roles, identifiers, prices,
> dates and records are fictional and were invented for this corpus. Nothing in
> this document describes a real cafe, product, person, place, organization or
> market, and nothing here is real-world pricing, accounting, budgetary, tax or
> financial advice. The access label on this document is a corpus test convention,
> not a real security control.

## 1. Purpose and basis

1.1 This record reconciles Harvest Combo promotion activity against the approved
promotion terms. It reports redemptions taken, subsidy incurred and the budget
position as at the reporting date, and it resolves the difference between the
advertised board price and the approved in-window price.

1.2 This record carries the authority label `derived`. It computes from the
canonical price and promotion terms established in the Canonical Price and
Promotion Ledger, **CM-FIN-001**, and it is not an independent source for any
price or term. [CM-FIN-001](CM-FIN-001-canonical-price-promotion-ledger.md) is the
input; this record is the computation. If this record and CM-FIN-001 ever appear
to differ on a price or an approved term, CM-FIN-001 governs and the difference is
recorded and escalated under the conventions in CM-ADM-001.

1.3 Every figure below is one of three things, and nothing else: an input taken
from CM-FIN-001 and named as such in Section 2; a reconciliation figure recorded
by this record, namely the redemption count in 3.1 and the subsidy budget in 5.1;
or arithmetic performed on those values and shown in full. No figure is asserted
on this record's own authority, and no price or approved term is originated here.

1.4 The reporting cut-off is **the close of Sol 4128**. The promotion window runs
from Sol 4120 through Sol 4135, so this record reports the first nine sols of a
sixteen-sol window. Sols 4129 through 4135 are not reconciled here and are not
forecast. This record is issued on Sol 4129, the sol after its cut-off.

1.5 The record is finance-only. Its access scope is `finance`, and it must not be
exposed to the `public`, `staff`, `ops` or `hr` capabilities. Under the visibility
lattice recorded in CM-ADM-001, a finance caller sees the public tier and the
finance tier only.

1.6 All amounts are stated in Marte scrip (MSC) and, where useful, in ticks at the
fixed conversion of 1 MSC = 100 ticks. All dates are Sol-relative under the Marte
Standard Sol calendar. No month-and-day calendar is used.

## 2. Inputs from CM-FIN-001

2.1 The following values are taken as inputs from CM-FIN-001. They are reproduced
here so that the computation can be checked, not to restate them as this
record's own findings. Each input remains canonical in CM-FIN-001 and nowhere
else.

| Input | Value | Source in CM-FIN-001 |
|---|---|---|
| Standard combo price | 4.00 MSC (400 ticks) | §3.1 |
| Approved reduction | 0.50 MSC (50 ticks) | §4.1, §4.2 |
| Approved in-window combo price | 3.50 MSC (350 ticks) | §4.2 |
| Promotion window | Sol 4120 through Sol 4135 inclusive (16 sols) | §4.3 |
| Redemption cap | 120 redemptions per sol | §5.1 |
| Redemption counting basis | A sale at the approved 3.50 MSC counts; a sale at another price does not | §5.2 |
| Promo code | Required per redemption; value, format, issuing route and validation not established | §5.3, §5.4 |

2.2 The internal consistency of the inputs is checked as follows, and the check is
arithmetic only: 400 ticks less 50 ticks equals 350 ticks, and 4.00 MSC less
0.50 MSC equals 3.50 MSC. The reduction is fixed, not a percentage, and it is not
recalculated against any other price.

2.3 The window length is arithmetic from the stated inclusive window: Sol 4120
through Sol 4135 is 16 sols. The portion covered by this record, Sol 4120 through
Sol 4128 inclusive, is 9 sols. The unreconciled remainder, Sol 4129 through
Sol 4135 inclusive, is 7 sols.

2.4 This record does not add to, vary or interpret these inputs. In particular it
does not establish a base price, a reduction, an in-window price, a cap or a
window; it adopts each as stated in CM-FIN-001 and computes with it.

## 3. Redemptions through Sol 4128

3.1 Through the close of Sol 4128, the reconciled count is **936 redemptions** at
the approved in-window price of 3.50 MSC, counted on the basis in 2.1.

3.2 The count is cumulative for the reported period. This record does not
establish a per-sol distribution, a daily maximum, a peak sol, or a take-up rate,
and none is to be inferred from the cumulative figure.

3.3 The count is consistent with the per-sol cap as a bound. Nine reported sols at
120 redemptions per sol give a maximum of 1,080 redemptions for the period
(9 × 120 = 1,080). The reported 936 does not exceed that maximum (936 ≤ 1,080).
This is a bound comparison only: it shows the cumulative count is not arithmetically
impossible under the cap. It does not show, and must not be read as showing, that
any particular sol was at, near or below the cap.

3.4 This record does not establish that any Harvest Combo was sold at 3.00 MSC or
at any other non-approved price. The 936 count reconciles approved-price
redemptions only. A sale at another price would not be a capped redemption under
CM-FIN-001 §5.2, and its treatment is outside this record.

## 4. Subsidy computation

4.1 Subsidy is the approved reduction multiplied by the number of approved
redemptions. At the approved reduction of 0.50 MSC per redemption:

| Step | Computation | Result |
|---|---|---|
| Reduction per redemption | Input from CM-FIN-001 §4.1 | 0.50 MSC (50 ticks) |
| Redemptions through Sol 4128 | Reported count, 3.1 | 936 |
| Subsidy incurred | 936 × 0.50 MSC | **468 MSC** |

4.2 In ticks the same computation is 936 × 50 ticks = 46,800 ticks, which is
468 MSC at 1 MSC = 100 ticks. The two forms agree exactly; there is no rounding
and no residual fraction of a tick.

4.3 The 468 MSC figure is the subsidy implied by the approved terms. It is not a
measure of revenue forgone against the board's advertised price, which is treated
separately in Section 6.

4.4 The unreconciled remainder of the window is not included in 4.1. No subsidy is
estimated, accrued or projected for Sol 4129 through Sol 4135 in this record.

## 5. Budget position

5.1 The full-window subsidy budget recorded for this reconciliation is **600 MSC**,
applying to the whole window Sol 4120 through Sol 4135. It is a single budget for
the window, not a per-sol allowance, and this record does not allocate it across
sols. It is a finance reconciliation parameter; it is not a price and not an
approved term under CM-FIN-001.

5.2 Against that budget, the position at the close of Sol 4128 is:

| Line | Computation | Result |
|---|---|---|
| Full-window budget | Stated budget | 600 MSC |
| Subsidy incurred through Sol 4128 | Section 4.1 | 468 MSC |
| Unspent balance at cut-off | 600 − 468 | **132 MSC** |
| Budget consumed at cut-off | 468 ÷ 600 | 0.78 (78 per cent) |

5.3 **The promotion is within budget as at the reporting date.** Cumulative
subsidy of 468 MSC at the close of Sol 4128 is less than the 600 MSC full-window
budget.

5.4 This is a position at a cut-off, not a full-window result. Seven sols of the
window remain unreconciled, and this record makes no forecast of their
redemptions, subsidy or budget consumption. The 132 MSC balance in 5.2 is stated
as a balance only; it is not expressed as a number of further redemptions, an
entitlement, an allowance or a projection, and none of those is to be derived
from it.

5.5 Whether the promotion finishes within budget cannot be certified until the
window closes and Sol 4129 through Sol 4135 are reconciled. Until then, 5.3 is the
whole of the budget finding.

## 6. Finding on the 3.00 MSC board claim

6.1 The public promotional board **CM-PUB-001** advertises the Harvest Combo at
**3.00 MSC** for Sol 4120 through Sol 4135.
[CM-PUB-001](CM-PUB-001-harvest-menu-promotional-board.md) is a `promotional`
document. Its figure is a promotional assertion attributed to that board. It is
not an approved price and repeating it does not make it one.

6.2 **3.00 MSC is not an approved price.** The approved in-window combo price is
**3.50 MSC**. That is settled in CM-FIN-001 §4.2 and §4.5, and it is an input to
this record, not a conclusion of it.

6.3 Two distinct differences are in play, and both are arithmetic. First, the
advertised 3.00 MSC (300 ticks) sits **0.50 MSC (50 ticks) below** the approved
in-window price of 3.50 MSC (350 ticks): 3.50 − 3.00 = 0.50 MSC. Second, honouring
3.00 MSC would imply a **1.00 MSC (100 ticks) reduction from the standard 4.00 MSC
(400 ticks) combo price**: 4.00 − 3.00 = 1.00 MSC, which is not the approved
0.50 MSC reduction. The first quantity measures the board against the approved
price; the second measures the board against the standard price and is the operand
used for the subsidy counterfactual in 6.4.

6.4 Applied to the same 936 redemptions, that implied reduction gives:

| Step | Computation | Result |
|---|---|---|
| Implied reduction from the standard price | 4.00 − 3.00 | 1.00 MSC (100 ticks) |
| Implied subsidy at that reduction | 936 × 1.00 MSC | **936 MSC** |
| Implied subsidy in ticks | 936 × 100 ticks | 93,600 ticks |
| Full-window budget | Section 5.1 | 600 MSC (60,000 ticks) |
| Excess over budget | 936 − 600 | **336 MSC** |

6.5 **The implied subsidy would breach the budget.** At a 1.00 MSC reduction,
936 redemptions imply 936 MSC of subsidy, which exceeds the 600 MSC full-window
budget by 336 MSC (936 > 600). The counterfactual 936 MSC is 1.56 times the
budget. This is a comparison of the advertised figure against the approved terms;
it is not a statement that 936 MSC was spent, because 3.00 MSC was not an
approved price and the reconciled redemptions in Section 3 were counted at
3.50 MSC.

6.6 The finding is therefore twofold and both parts are required. First, the board
figure is not an approved price and the approved in-window price governs. Second,
the board figure is not budget-neutral: at the observed redemption count it would
imply a subsidy that exceeds the approved budget. Neither point is sufficient
alone, and neither is a statement about the board's good faith or about what any
customer was told.

6.7 CM-FIN-001 §4.5 and §6.4 already settle the authority question and assign the
quantification to this record. The quantification is Section 6.3 to 6.5. The board
remains `current` and `promotional`; this record does not supersede, correct or
amend it.

## 7. Limits and unknowns

7.1 This record reconciles approved-price redemptions and subsidy only. It does not
establish a price, a reduction, an in-window price, a cap or a window; those remain
canonical in CM-FIN-001.

7.2 Not established, and not to be inferred:

- a per-sol or daily redemption distribution for Sol 4120 through Sol 4128;
- any redemption count, subsidy figure or budget outcome for Sol 4129 through
  Sol 4135;
- the promo-code value, format, issuing route or validation method;
- the treatment of a sale at or beyond the per-sol cap, or the handling of a code
  failure at the counter;
- whether any sale occurred at 3.00 MSC or at any other non-approved price;
- any margin, cost-of-goods or contribution figure, which is outside this record's
  scope and is not derivable from the figures stated here.

7.3 The unspent balance in 5.2 is measured at the cut-off and carries the limit
stated once in 5.4. It is not restated here.

7.4 This record is finance-only and sits outside the staff, ops and hr tiers. It
does not quote, summarise or restate content from any of those tiers, and it is not
to be restated into one. The only public-tier content it uses is the CM-PUB-001
3.00 MSC board claim cited in 6.1, which is reproduced as a promotional assertion
for reconciliation and attributed to that board.

7.5 The settlement is named only as Aurelia Commons. No street, landmark,
neighbouring-entity or outside-settlement fact is established here, and none is to
be inferred from this document.

7.6 Where a figure here appears to conflict with CM-FIN-001, the conflict is
recorded and escalated under CM-ADM-001. It is not resolved by adjusting either
document, and it is not resolved by a reader outside the finance capability.

## 8. Approval and revision record

8.1 The accountable owner role for this record is the Finance Steward. In-world
approval is recorded against that role, and this record was approved by the Finance
Steward on Sol 4129. Meta corpus content approval is a separate act and is not
recorded here.

8.2 Control details for this issue:

| Field | Value |
|---|---|
| Document ID | CM-FIN-002 |
| Version | 1.0 |
| Status | current |
| Authority | derived |
| Access scope | finance |
| Reporting cut-off | Close of Sol 4128 |
| Issued | Sol 4129 |
| Approved | Sol 4129 |
| Effective | Sol 4129 |
| Next review | Sol 4189 |

8.3 The review date is a scheduled review point, not an automatic expiry. This
record remains current beyond the review date until it is revised or superseded
under the conventions in CM-ADM-001.

8.4 Revisions are recorded, not annotated. A change to a reconciled figure, to the
budget position, to the status, to the authority label or to the access scope
increments the version and is entered in the revision record below with its date,
its summary and the approving owner role.

| Version | Date | Status | Summary | Approved by |
|---|---|---|---|---|
| 1.0 | Sol 4129 | current | Initial issue: reconciliation of 936 approved-price redemptions and 468 MSC subsidy through Sol 4128 against the 600 MSC full-window budget, and quantification of the 3.00 MSC board claim. | Finance Steward |
