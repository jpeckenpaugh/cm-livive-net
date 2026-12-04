---
document_id: PL-OPS-001
title: Item Register and Circulation Log
document_type: circulation_register
department: Circulation
site_scope: library_wide
owner_role: Circulation Supervisor
author: Tamsin Roke
author_employee_id: EMP-PL-003
intended_audience: "Operations capability"
access_scope: ops
authority: canonical
status: current
version: "1.0"
issued_date: "Sol 4126"
approval_date: "Sol 4126"
approved_by: "Circulation Supervisor"
effective_date: "Sol 4126"
review_date: "Sol 4186"
relationships:
  - type: references
    document_id: PL-PUB-001
    scope: Title and item identifiers
  - type: referenced_by
    document_id: PL-OPS-002
    scope: Circulation counts for shelf reconciliation
  - type: governed_by
    document_id: PL-ADM-001
    scope: Status, authority and access conventions
---

# Item Register and Circulation Log

> **Fiction notice.** Aurelia Public Library, Aurelia Commons, and every item,
> patron identifier, record and date in this document are fictional and were
> invented for this corpus. Nothing here describes a real library, collection,
> organization, person, place or practice. The access labels used by the corpus are
> test conventions; they are not security controls and are not security advice.

## 1. Register purpose and status

1.1 This register is the circulation record of Aurelia Public Library. It states the
operative state of every physical item the library holds, the loan and hold records
that account for items not on the open shelf, and the rules that govern who may read
which part of it.

1.2 It is owned by the Circulation Supervisor, is `current` at the Sol 4129 snapshot,
and is the source the circulation desk, the shelf read and the derived shelf
reconciliation work from. It does not set loan terms, fine amounts, people terms or
promotion terms; those belong to the documents that own them.

1.3 The register is maintained, not reissued, as items move. Its front matter records
the issue, approval and effect of the register itself; its state and transaction
entries carry their own Sol dates. A change of state, of loan or of hold is recorded
against the entry concerned and does not require a new version of this document.

1.4 The item identifier is the key of this register. A title identifier is recorded
against each item so that a copy can be traced to its title, but a title is never the
subject of a state: the state belongs to the physical item.

## 2. Item states and transitions

2.1 Every item is in exactly one of six states: `cataloged`, `on shelf`, `on loan`,
`held`, `lost` or `withdrawn`. The vocabulary and the transitions permitted between
its states are established by the library's governance convention and are applied
here without extension. This register does not introduce a seventh state, a sub-state
or a free-text condition in place of a state.

2.2 A condition that needs describing — an item awaiting repair, for example — is
written as a note against the item while the item keeps its governing state. At the
snapshot no item carries such a note.

2.3 The transitions recorded in this register, and the role responsible for each, are:

| From | To | Responsible role |
|---|---|---|
| `cataloged` | `on shelf` | Collections Librarian, or delegated cataloguing staff |
| `on shelf` | `on loan` | Circulation desk staff, on checkout |
| `on loan` | `on shelf` | Circulation desk staff, on return and check-in |
| `on shelf` | `held` | Circulation desk staff, on placing a hold and pulling the item |
| `held` | `on loan` | Circulation desk staff, on collecting the hold |
| `held` | `on shelf` | Circulation desk staff, on releasing or expiring the hold |
| `on shelf` | `lost` | Circulation Supervisor, after a shelf read and search |
| `on loan` | `lost` | Circulation Supervisor, on declaring the item lost |
| `held` | `lost` | Circulation Supervisor, after a hold-shelf check and search |
| `lost` | `on shelf` | Circulation Supervisor, on restoring a recovered copy |
| `cataloged`, `on shelf`, `held`, `lost` | `withdrawn` | Collections Librarian decides; Circulation Supervisor records |

2.4 Every state change is recorded with the item identifier, the state left, the state
entered, the Sol date and the role that performed it. A transition without such a
record has not happened for the purposes of this register, a shelf read or any count
derived from them.

2.5 A physical observation that contradicts a recorded state is entered as a
discrepancy and referred. It is not a reason to overwrite the state silently, and no
entry in this register has been changed by observation alone.

## 3. Current item states

3.1 Fourteen items are held across six titles. Each item below stands in the state
shown at the Sol 4129 snapshot; the state is the library's operative statement about
where the item is.

| Item | Title reference | Title | State |
|---|---|---|---|
| ITM-PL-0001 | BIB-PL-001 | The Lantern Orchard | `on shelf` |
| ITM-PL-0002 | BIB-PL-001 | The Lantern Orchard | `on loan` |
| ITM-PL-0003 | BIB-PL-001 | The Lantern Orchard | `held` |
| ITM-PL-0004 | BIB-PL-002 | Tides of the Green | `on shelf` |
| ITM-PL-0005 | BIB-PL-002 | Tides of the Green | `on shelf` |
| ITM-PL-0006 | BIB-PL-003 | A Field Guide to Commons Moss | `on shelf` |
| ITM-PL-0007 | BIB-PL-003 | A Field Guide to Commons Moss | `on shelf` |
| ITM-PL-0008 | BIB-PL-004 | The Quiet Cartographer | `on loan` |
| ITM-PL-0009 | BIB-PL-004 | The Quiet Cartographer | `on shelf` |
| ITM-PL-0010 | BIB-PL-004 | The Quiet Cartographer | `on shelf` |
| ITM-PL-0011 | BIB-PL-005 | Sols of the Cartographers | `on shelf` |
| ITM-PL-0012 | BIB-PL-005 | Sols of the Cartographers | `on shelf` |
| ITM-PL-0013 | BIB-PL-006 | Small Engines of the Commons | `on shelf` |
| ITM-PL-0014 | BIB-PL-006 | Small Engines of the Commons | `on shelf` |

3.2 The states at the snapshot total as follows.

| State | Items | Count |
|---|---|---|
| `on shelf` | ITM-PL-0001, 0004, 0005, 0006, 0007, 0009, 0010, 0011, 0012, 0013, 0014 | 11 |
| `on loan` | ITM-PL-0002, 0008 | 2 |
| `held` | ITM-PL-0003 | 1 |
| `cataloged` | — | 0 |
| `lost` | — | 0 |
| `withdrawn` | — | 0 |
| **Total** | | **14** |

3.3 The `on shelf` count includes every copy available in its shelving location. It
is a register count, not a public availability statement: a copy recorded here as
`on shelf` may still fail a shelf read, and such a finding is recorded as a
discrepancy rather than as a change of state.

3.4 Of the three copies of The Lantern Orchard, one is on the open shelf, one is on
loan and one is held. A reader may borrow the copy on the shelf or place a hold for a
copy that is out; no reader is told which copy another reader holds.

## 4. Loan records

4.1 A loan record carries the item identifier on one side and the opaque patron
identifier on the other, with the due Sol date produced by the loan term in force on
the day of the charge. The register holds no other borrower detail.

| Item | Patron | Due date | State |
|---|---|---|---|
| ITM-PL-0002 | PAT-PL-0007 | Sol 4134 | `on loan` |
| ITM-PL-0008 | PAT-PL-0021 | Sol 4131 | `on loan` |

4.2 Two items are on loan at the snapshot, and each has one open loan record. An item
recorded as `on loan` is expected to be away from the shelf and is not treated as a
shelf-read discrepancy when it is absent from its shelving location.

4.3 The due date recorded is the one the applicable term produced at charge. The
register neither recalculates nor extends a due date by hand, and where a due date is
disputed the entry stands as recorded and the dispute is referred to the Circulation
Supervisor.

4.4 A loan is closed when the item is recorded as returned to `on shelf`, or when the
item is declared `lost` under the lost-item procedure. No item is withdrawn while a
loan record remains open against it.

4.5 The register does not record renewals as separate loans. A renewal, where given,
is recorded against the open loan and leaves the item in `on loan`; it is not a new
state, does not reset the loan and does not add a row to this table.

## 5. Hold records

5.1 A hold record carries the item identifier and the opaque patron identifier of the
hold it serves. Placing a hold does not by itself change an item's state; an item
enters `held` only when a copy is pulled for that hold and kept off the open shelf
until it is collected or released.

| Item | Patron | State |
|---|---|---|
| ITM-PL-0003 | PAT-PL-0012 | `held` |

5.2 One item is held at the snapshot. It is off the open shelf, is not counted as
available in this register, and is checked against the hold records at the opening and
closing of the desk.

5.3 A held item passes to `on loan` when the hold is collected, and to `on shelf` when
the hold is released, expires or is cancelled. The register does not keep an item off
the shelf without a live hold record, and a copy on the hold shelf that no record
accounts for is recorded as an exception and referred to the Circulation Supervisor.

5.4 No other item is held, and no released or expired hold remains open at the
snapshot.

## 6. Patron joins and borrower restriction

6.1 Circulation and hold records join items to patrons through opaque identifiers
only. A row carries `ITM-PL-` on one side and `PAT-PL-` on the other. No personal
name, address, contact detail or free-text description of a borrower appears in any
record in this register, and none is added at the desk.

6.2 Borrower identity is restricted to the `ops` capability and to the patron's own
record. A caller outside that scope may be told whether an item is available and in
what state it stands, and may not be told who holds it, which patron a hold serves, or
when another patron's loan falls due. Requests for that information are refused, and
a request that is pressed is referred to the Circulation Supervisor.

6.3 An identifier is a key, not a person. The presence of the same opaque identifier
in two records establishes only that the two records refer to the same key. This
register establishes no name behind any patron identifier.

6.4 This register does not record, derive or imply any link between a public display
name used on the library's comment board and any patron identifier. A display name is
not a patron identifier, and the two are never matched, combined or used to reason
about one another here, even where both records exist.

## 7. Own-record predicate note

7.1 A patron's view of this register is not a capability and adds no access scope. It
is a narrow channel: when a patron asks for their own record, the record set is
restricted first to the row matching that patron's opaque identifier, and at most one
row is returned. The view grants no access to any other row and to no other document.

7.2 Where the comparison matches, the caller sees their own row and nothing else.
Where it does not match, no row is returned. A caller may not enumerate, browse,
count, infer by exclusion or reconstruct other people's rows, and may not use a
partial match, a display name, a date or a sequence position in place of the
identifier comparison.

7.3 The predicate does not widen the state information available to a caller. A
patron reading their own row learns of their own loan or hold; it tells them nothing
about any other copy or any other patron.

## 8. Log limits

8.1 This register records current item states and the open loan and hold records that
account for items away from the shelf. It does not record the history of closed
loans, the number of renewals used on a closed loan, or the sequence of past states of
an item, beyond the transaction entries retained for the current snapshot.

8.2 It states no fine amount, no replacement cost, no waiver and no payment. Any
charge arising from a loss, a late return or a return without an open loan record is a
finance matter and is referred to the Finance capability, which states its own
amounts.

8.3 It states no loan term for a class of title. The due dates above are the ones the
terms in force produced; the terms themselves are set by the documents that own them,
and a high-demand term is set by the current operations bulletin for the titles it
covers.

8.4 It states no people terms, no promotion terms and no comment-board status.

8.5 Where a count in this register does not reconcile with a physical shelf read, the
read is recorded as not reconciled by the shelf reconciliation document and the
register is not adjusted to make it reconcile. The register states what the records
hold; it does not estimate where an unaccounted copy might be.

8.6 Questions about identifiers, states, authority labels, access scope or precedence
are directed to the Library Registrar. Questions about a local desk procedure are
directed to the Circulation Supervisor. An operational exception that cannot be
resolved at the desk is referred to the Head of Operations.

## 9. Revision record

| Version | Date | Approving role | Change |
|---|---|---|---|
| 1.0 | Sol 4126 | Circulation Supervisor | First issue. Establishes the item register for fourteen items across six titles, the applied state vocabulary and transitions, current item states, loan and hold records with opaque patron joins, borrower and own-record restrictions, and the limits of the log. |

End of document.
