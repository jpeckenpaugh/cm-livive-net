---
document_id: PL-FIN-002
title: Reading-Season Fine-Free Reconciliation
document_type: finance_reconciliation
department: Finance
site_scope: library_wide
owner_role: Finance Officer
author: Corin Ashe
author_employee_id: EMP-PL-007
intended_audience: "Finance capability"
access_scope: finance
authority: derived
status: current
version: "1.0"
issued_date: "Sol 4129"
approval_date: "Sol 4129"
approved_by: "Finance Officer"
effective_date: "Sol 4129"
review_date: "Sol 4189"
relationships:
  - type: references
    document_id: PL-FIN-001
    scope: Canonical fine schedule and approved amnesty
  - type: references
    document_id: PL-PUB-003
    scope: Promotional fine-free claim being reconciled
  - type: governed_by
    document_id: PL-ADM-001
    scope: Status, authority and access conventions
---

# Reading-Season Fine-Free Reconciliation

> **Fiction notice.** Aurelia Public Library, Aurelia Commons, and every role,
> identifier, amount and date in this document are fictional and were invented for
> this corpus. Nothing here describes a real library, organisation, person, place or
> practice. The amounts below are invented for retrieval testing; they are not
> financial guidance and they are not a statement of any real charge, waiver or
> budget.

## 1. Purpose and basis

1.1 This document reconciles one promotional assertion against the library's approved
fine terms. It answers three questions and no others: what the approved amnesty
forgave, what a waiver of the whole Reading Season would have forgiven, and what the
difference between those two figures is.

1.2 It is a `derived` document. It computes its content from two named sources and
states that basis. It settles no fine term, no waiver and no amount of its own. The
tick-and-MSC arithmetic below is reproducible from the canonical terms cited in
section 2 and the two supplied measured unit counts; the counts themselves are
supplied measurements and are not computed here. Where this document and a canonical
source differ, the canonical source governs the term and this document is corrected.

1.3 The two sources are:

- the library's finance ledger, which establishes the overdue fine schedule and the one
  approved amnesty, and is `canonical` for both;
- the public Reading-Season notice board, which carries a fine-free statement
  attributed to Commons Reading Friends and is `promotional` for that statement.

1.4 The ledger's amounts are quoted here as inputs to arithmetic, not restated as this
document's own authority. This document adds the computation and the finding; it does
not add a term.

1.5 It is held at the finance access scope and is not disclosed outside it. It contains
no personnel term, no loan period, no item state, no circulation record and no comment
content. Where this reconciliation meets a document that owns such a subject, each
governs its own.

1.6 Amounts are stated in Marte scrip (MSC) and in ticks, where 1 MSC equals 100 ticks.
A total given in ticks and the same total given in MSC are one value, not two.

## 2. Inputs

2.1 **Overdue rate.** The overdue fine is 5 ticks per sol per item. The rate applies to
each item separately; several overdue items accrue separately and are not pooled before
a limit is applied.

2.2 **Per-item limit.** The overdue fine is capped at 120 ticks per item, a ceiling
reached after the twenty-fourth overdue sol on that item. Sols beyond the twenty-fourth
add nothing to that item. The counting unit used in this reconciliation is the
chargeable overdue-sol unit, so a sol that adds nothing because an item has reached the
cap is not counted. The cap is a ceiling on an item's fine, not a ceiling on the number
of items that may accrue one.

2.3 **Approved amnesty.** One amnesty is approved and it is one-time: overdue fines are
waived for items returned from Sol 4120 to Sol 4126 inclusive. The window is closed at
both ends, it is not renewable and it is not extendable, and it waives overdue fines
only. It does not waive a lost-item replacement charge or a processing charge, and it
does not alter the rate or the cap in 2.1 and 2.2.

2.4 **Promotional claim.** The public Reading-Season board carries a statement
attributed to Commons Reading Friends that overdue fines are waived for the whole
Reading Season, now through Sol 4135. The board presents that statement as the words of
the body that made it and says in terms that it is not the library's own statement of
its terms. The claim is `promotional`: it is a claim about a fee, not a term of the
library's schedule.

2.5 **Measured units.** Two counts of chargeable overdue-sol units are supplied as
fixed inputs to this reconciliation from the fine-administration extract, and neither
is an output of this document. They are used as supplied and are not decomposed per
item or per sol.

| Measure | Overdue-sol units |
|---|---|
| Supplied count for returns inside the approved amnesty window, Sol 4120-4126 inclusive | 590 |
| Supplied count for the full Reading Season through Sol 4135 | 1,680 |

2.6 The two counts are not independent samples and are not added together. The first is
contained within the second. Both are counted at the rate and cap in 2.1 and 2.2, so a
unit already absorbed by an item's cap appears in neither count.

## 3. Approved amnesty arithmetic

3.1 The approved waiver is the first count at the approved rate.

3.2 Step by step:

- 590 overdue-sol units, each chargeable at 5 ticks per sol;
- 590 x 5 = 2,950 ticks;
- 2,950 ticks / 100 = 29.50 MSC.

3.3 Stated once in both denominations: **29.50 MSC (2,950 ticks)**. This is the whole
of the effect of the approved amnesty. It is an amount forgiven, recorded as a waiver
and not as a receipt.

3.4 The computation applies the approved rate to the units inside the approved window
and to nothing else. It does not extend the window, does not waive a lost-item or
processing charge, and does not alter the cap.

## 4. Full-season counterfactual

4.1 The counterfactual answers a hypothetical question: what would have been forgiven
if the promotional claim had been the library's term, so that overdue fines were waived
for the whole season through Sol 4135.

4.2 Step by step:

- 1,680 overdue-sol units, each chargeable at 5 ticks per sol;
- 1,680 x 5 = 8,400 ticks;
- 8,400 ticks / 100 = 84.00 MSC.

4.3 Stated once in both denominations: **84.00 MSC (8,400 ticks)**.

4.4 This figure is a counterfactual. It is not a waiver that was granted, not an amount
payable, not a receivable, not a charge against any line, and not an approved term of
any kind. It exists to measure the size of the claim, and it is labelled as a
counterfactual wherever it appears.

## 5. Difference and approval position

5.1 The difference between the counterfactual and the approved waiver is the part of
the promotional claim that has no approved instrument behind it.

5.2 In units: 1,680 - 590 = **1,090 overdue-sol units**.

5.3 In ticks: 1,090 x 5 = **5,450 ticks**.

5.4 In MSC: 5,450 / 100 = **54.50 MSC**.

5.5 The same difference is reached from the two totals, which is the check that the
three figures are internally consistent: 84.00 MSC - 29.50 MSC = 54.50 MSC, and
8,400 ticks - 2,950 ticks = 5,450 ticks.

5.6 **The 54.50 MSC (5,450 ticks, 1,090 units) difference is not approved.** No
instrument approves it, no window covers it, and no delegation authorises it. It is
recorded here as an unapproved amount because a reader of the promotional claim would
otherwise take it to be waived.

5.7 The three figures and their relationship:

| Item | Overdue-sol units | Ticks | MSC | Status |
|---|---|---|---|---|
| Approved amnesty, returns Sol 4120-4126 | 590 | 2,950 | 29.50 | Approved |
| Full-season counterfactual, through Sol 4135 | 1,680 | 8,400 | 84.00 | Counterfactual, not approved |
| Difference | 1,090 | 5,450 | 54.50 | Not approved |

## 6. Budget and approval position

6.1 A forgiven overdue fine is a revenue effect. It is not a charge to the acquisitions
budget line, which is a spending line for collection material. The two are separate
effects and are neither offset nor netted against each other, and this reconciliation
does not measure one against the other.

6.2 No committed, encumbered, spent or remaining balance is stated here. This document
records the effect of a waiver and the size of a claim; it is not a cash book, a
receipts journal or a patron account statement.

6.3 The approval position is narrow. The approved terms are the overdue rate, the
per-item cap, the lost-item charges and the single one-time amnesty for returns
Sol 4120-4126. No whole-season suspension of overdue fines is approved, no suspension
running through Sol 4135 is in force at any point in the Reading Season, and no waiver
is approved outside the closed amnesty window.

6.4 There is no second amnesty, no extension of the window, no retroactive application
to a return before Sol 4120, and no discretionary waiver of an overdue fine outside the
approved terms. No waiver of a lost-item replacement charge or a processing charge is
approved.

6.5 A change to the approved terms is a revision of the canonical ledger, approved by
the Finance Officer before it takes effect. It is not made by this reconciliation, and
this reconciliation is re-derived if the terms change.

## 7. Finding on the fine-free claim

7.1 The claim on the public board and the approved terms do not agree. The claim says
overdue fines are waived for the whole Reading Season through Sol 4135; the approved
terms waive overdue fines only for items returned Sol 4120-4126 inclusive.

7.2 The two sides are not of equal authority. The claim is `promotional` and is
attributed to Commons Reading Friends, which made it and is named as having made it.
The schedule and the amnesty are `canonical` and settle the amount payable. Where they
differ, the canonical terms govern the amount payable and the claim remains a claim.

7.3 Finance's finding, within its own scope, is therefore:

- the whole-season suspension of overdue fines described in the promotional claim is
  **not approved**, and no suspension through Sol 4135 is in force;
- the only approved waiver is the limited one-time amnesty for returns Sol 4120-4126
  inclusive, whose effect is **29.50 MSC (2,950 ticks)**;
- the balance of the claim, **54.50 MSC (5,450 ticks)**, measured against the full-season
  counterfactual of 84.00 MSC (8,400 ticks), is **not approved** and is not waived;
- the overdue rate, the per-item cap and the lost-item charges continue in force for
  every item not returned inside the approved window.

7.4 This finding resolves the finance half of the conflict, and it resolves it from the
canonical terms and the arithmetic. It does not convert the promotional statement into
a term, does not adopt the broader claim, and does not treat the canonical terms as
withdrawn because a later notice asserts otherwise.

7.5 The finding states amounts and approval status only. It makes no statement about any
individual patron, any individual item, any comment on the public board, or any
personnel matter, and none of those is in scope here.

## 8. Limits and unknowns

8.1 The two unit counts in section 2.5 are aggregate inputs. No per-item, per-day or
per-patron breakdown of either count is recorded in this document, and none is to be
reconstructed from the totals. The figure of 1,090 units is a difference between two
aggregates, not a list of units.

8.2 This document records the effect of a waiver. It does not record what was collected,
what remains collectible, what was written off in any account, or when any receipt was
posted. Those are not established here.

8.3 The claim is reconciled as a statement about terms. Its wording beyond the fine
statement, its audience, its reach and the effect it had on any reader are not
established by this document and are not estimated.

8.4 Where an input is missing, the derived result is limited to what the available
inputs support. Nothing in section 2.5 is treated as missing, and no figure here is
back-calculated from a desired total.

8.5 Questions about the rate, the cap, the lost-item charges, the amnesty or any amount
in this reconciliation are directed to the Finance Officer, who owns both the ledger
and this reconciliation. Questions about document identifiers, status or authority
labels are directed to the Library Registrar.

## 9. Approval and revision record

9.1 This version was approved by the Finance Officer on Sol 4129 and takes effect on
Sol 4129. It is `current` and is due for review on Sol 4189.

9.2 A revision that changes a stated amount, a count, a scope or a rule is a major
revision and is approved by the Finance Officer before it takes effect. A change of
wording that leaves every amount and every stated rule unchanged is a minor revision.

| Version | Date | Approving role | Change |
|---|---|---|---|
| 1.0 | Sol 4129 | Finance Officer | First issue. Reconciles the attributed fine-free claim against the canonical schedule and approved amnesty: 29.50 MSC forgiven under the approved window, 84.00 MSC under the full-season counterfactual, and 54.50 MSC not approved. |

End of document.
