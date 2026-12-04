---
document_id: CM-FIN-001
title: Canonical Price and Promotion Ledger
document_type: price_ledger
department: Finance
site_scope: cafe_wide
owner_role: Finance Steward
author: Nessa Quill
author_employee_id: EMP-CM-004
intended_audience: "Finance capability"
access_scope: finance
authority: canonical
status: current
version: "1.0"
issued_date: "Sol 4115"
approval_date: "Sol 4115"
approved_by: "Finance Steward"
effective_date: "Sol 4120"
review_date: "Sol 4175"
relationships:
  - type: governs
    document_id: CM-PUB-001
    scope: Canonical pricing and approved promotion terms
  - type: referenced_by
    document_id: CM-FIN-002
    scope: Reconciliation against approved terms
  - type: governed_by
    document_id: CM-ADM-001
    scope: Status, authority and access conventions
---

# Canonical Price and Promotion Ledger

> **Fiction notice.** Cafe Marte, Aurelia Commons, its roles, identifiers, menu,
> prices, dates and records are fictional and were invented for this corpus.
> Nothing in this document describes a real cafe, product, person, place,
> organization or market, and nothing here is real-world pricing, promotional,
> accounting, tax or financial advice. The access label on this document is a
> corpus test convention, not a real security control.

## 1. Purpose and authority

1.1 This ledger is the canonical record of base prices and approved promotion
terms for Cafe Marte, Aurelia Commons. It is issued by the Finance Steward and is
the finance-side authority for any question about what an item costs or what
promotion has been approved.

1.2 It establishes exactly two things: the base price schedule in Section 2 and
Section 3, and the approved harvest promotion in Section 4 and Section 5. It does
not establish demand, cost, margin, redemption volume, subsidy or budget figures.
Those are reconciled separately in the record described in Section 6.

1.3 This document carries the authority label `canonical`, as defined in the
document control and access convention CM-ADM-001. Where a promotional or
anecdotal statement differs from a price or term stated here, the statement here
governs and the other statement is attributed to its own source and authority.

1.4 This ledger governs the pricing and approved promotion terms published on the
public promotional board CM-PUB-001. It governs those terms only; it does not
adopt the board's wording, offers, hours or access information, and it does not
extend any approved term beyond the scope stated in Section 4.

1.5 This document is finance-only. Its access scope is `finance`, and it must not
be exposed to the `public`, `staff`, `ops` or `hr` capabilities. Under the
visibility lattice recorded in CM-ADM-001, a finance caller sees the public tier
and the finance tier only; this document therefore sits outside every other
capability's view and is not to be quoted, summarised or restated into one.

1.6 All amounts are stated in Marte scrip (MSC) and in ticks, at the fixed
conversion of 1 MSC = 100 ticks. All dates are Sol-relative under the Marte
Standard Sol calendar. No month-and-day calendar is used and no Sol number is
converted to one.

## 2. Base price schedule

2.1 The canonical base prices in force from the effective date of this ledger are:

| Item | Price (MSC) | Price (ticks) |
|---|---:|---:|
| Solbrew | 1.75 | 175 |
| Sweet roll | 2.25 | 225 |

2.2 The tick values are exact, not rounded. At 1 MSC = 100 ticks, 1.75 MSC is
175 ticks and 2.25 MSC is 225 ticks. There is no residual fraction of a tick in
either price, and no rounding rule is applied or required.

2.3 These are base prices. They apply to the items named, in the quantities and
forms served at the counter, and they are stated before any approved promotion is
applied. Section 4 states the only approved reduction that applies to them.

2.4 The schedule is exhaustive for the items it names. This ledger does not
establish a base price for any other item, size, add-on or seasonal product. An
item absent from 2.1 has no canonical price in this document, and its price is not
to be inferred from these figures, from a neighbouring item, or from a
promotional statement.

2.5 A price stated in this schedule remains in force until this ledger is revised
under Section 7. It is not varied by a promotional notice, a counter display, a
verbal quotation or a working record.

## 3. Standard combo price

3.1 The standard combo — one solbrew and one sweet roll — has a canonical price of
**4.00 MSC (400 ticks)**.

3.2 The combo price reconciles to its components without remainder: 175 ticks
(solbrew) plus 225 ticks (sweet roll) equals 400 ticks (4.00 MSC). The arithmetic
is stated so that the combo price can be checked against Section 2 rather than
taken on assertion.

3.3 The standard combo price is the reference price for the harvest promotion in
Section 4. The approved reduction is applied to this price, and the resulting
in-window price is stated in 4.2.

3.4 The combo is priced as a single counter item. This ledger does not establish
substitution rules, partial-combo pricing, or the price of either component when
sold separately beyond the base prices already stated in 2.1.

## 4. Approved harvest promotion

4.1 One promotion is approved for the harvest window. Its terms are:

| Term | Approved value |
|---|---|
| Promoted item | Harvest Combo (one solbrew and one sweet roll) |
| Reference price | 4.00 MSC (400 ticks), the standard combo price in 3.1 |
| Approved reduction | 0.50 MSC (50 ticks) |
| Approved in-window price | 3.50 MSC (350 ticks) |
| Window | Sol 4120 through Sol 4135 inclusive |
| Redemption cap | 120 redemptions per sol |
| Condition | A valid promo code is required per redemption |

4.2 The approved in-window price is **3.50 MSC (350 ticks)**. It is the standard
combo price less the approved reduction: 400 ticks minus 50 ticks equals 350
ticks, and 4.00 MSC minus 0.50 MSC equals 3.50 MSC. The reduction is fixed; it is
not a percentage, and it is not recalculated against any other price.

4.3 The window is Sol 4120 through Sol 4135 inclusive, being sixteen sols. The
approved price applies on each sol of that window and on no sol outside it.
Before Sol 4120 the standard combo price of 4.00 MSC applies; from Sol 4136 the
standard combo price applies again. No extension, early start or partial-window
variation is approved.

4.4 The promotion applies to the Harvest Combo only. It does not reduce the base
price of solbrew, the base price of sweet roll, the price of either component
bought separately, or the price of any other item. A reduction is not to be
extended by analogy to an adjacent item or to a different combination.

4.5 **3.00 MSC is not an approved price.** It is not the approved in-window price,
it is not a base price for any item in Section 2, and it is not approved for any
sol inside or outside the window. A transaction at 3.00 MSC would not be a
transaction at an approved price under this ledger.

4.6 The public promotional board CM-PUB-001 advertises the Harvest Combo at
3.00 MSC for Sol 4120 through Sol 4135. That figure is a `promotional` assertion
attributed to that board. It is recorded here only so that the difference between
the two sources is visible to a finance reader. It does not amend Section 2,
Section 3 or 4.2, it is not adopted by this ledger, and repeating it does not make
it approved.

4.7 This ledger is the canonical price source for the items and terms it states.
Where the board's advertised figure and the approved terms differ, the approved
terms in 4.2 govern, and the board figure is answered as a promotional claim with
its own authority label. The reconciliation of the advertised figure against the
approved terms is a separate finance record, described in Section 6.

Related document:

- [Harvest Menu and Promotional Board (CM-PUB-001)](CM-PUB-001-harvest-menu-promotional-board.md)

## 5. Redemption cap and promo code

5.1 The promotion is capped at **120 redemptions per sol**. The cap is stated per
sol, not for the window as a whole: it is measured afresh on each sol from Sol 4120
through Sol 4135 inclusive, and it is not carried forward, accumulated across sols,
or traded between sols.

5.2 A redemption counts against the cap when the Harvest Combo is sold at the
approved in-window price of 3.50 MSC under 4.2. A sale at any other price is not a
capped redemption under this section, and a sale at 3.00 MSC is not an approved
redemption at all.

5.3 **A valid promo code is required for each redemption.** A Harvest Combo sold
at the approved price without a valid promo code does not meet the approved terms
of this promotion.

5.4 This ledger establishes the requirement for a promo code and nothing further
about it. The code value, its format, the route by which a code is issued, and the
manner in which a code is validated are **not established by this ledger**. Those
details are not to be inferred from this document, from the board, or from a
working record, and no code is to be invented to fill the gap.

5.5 This ledger does not establish what happens at or beyond the cap — whether
further sales are refused, sold at the standard combo price, or recorded some
other way — and it does not establish how a code failure is handled at the
counter. Treatment beyond the stated cap and condition is outside the scope of
this document.

5.6 This ledger states the cap and the condition only. It records no count of
redemptions on any sol, no cumulative count for the window, and no measure of
take-up against the cap. Those are reconciliation matters and are maintained in
the record described in Section 6.

## 6. Margin and reconciliation note

6.1 This ledger establishes prices and promotion terms only. It states no margin,
no cost of goods, no contribution, no subsidy rate and no budget, and none of
those figures is to be derived from the prices stated here.

6.2 Reconciliation of promotion activity — redemptions taken, subsidy incurred and
budget consumed against the approved terms — is maintained in the separate finance
reconciliation record at the finance scope. That record is `derived`: it computes
from the canonical prices and terms established here and must name them as its
inputs.

6.3 The division of labour between the two records is deliberate. This document is
the input; the reconciliation record is the computation. A question about what a
price or an approved term is belongs here. A question about how many redemptions
were taken, what subsidy that implies, or how much budget remains belongs to that
reconciliation record.

6.4 The advertised figure in 4.6 is settled by 4.5-4.7, and the quantification of
any difference between it and the approved terms belongs to that reconciliation
record and is not stated here.

6.5 If a reconciliation in that record appears to conflict with a price or term in
this document, the conflict is recorded and escalated under the conventions in
CM-ADM-001. It is not resolved by adjusting this ledger by annotation, and it is
not resolved silently in the reconciliation.

## 7. Approval and revision record

7.1 The accountable owner role for this ledger is the Finance Steward. In-world
approval is recorded against that role, and this document was approved by the
Finance Steward on Sol 4115. Meta corpus content approval is a separate act and is
not recorded here.

7.2 Control details for this issue:

| Field | Value |
|---|---|
| Document ID | CM-FIN-001 |
| Version | 1.0 |
| Status | current |
| Authority | canonical |
| Access scope | finance |
| Issued | Sol 4115 |
| Approved | Sol 4115 |
| Effective | Sol 4120 |
| Next review | Sol 4175 |

7.3 The review date is a scheduled review point, not an automatic expiry. The
ledger remains current beyond the review date until it is revised or superseded
under the conventions in CM-ADM-001.

7.4 Revisions are recorded, not annotated. A change to a price, to an approved
term, to the status, to the authority label or to the access scope increments the
version and is entered in the revision record below with its date, its summary and
the approving owner role.

| Version | Date | Status | Summary | Approved by |
|---|---|---|---|---|
| 1.0 | Sol 4115 | current | Initial issue of the canonical base price schedule and the approved harvest promotion terms. | Finance Steward |
