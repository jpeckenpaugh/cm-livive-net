---
document_id: CM-ADM-001
title: Document Control and Access Convention
document_type: governance_policy
department: Cafe Operations
site_scope: cafe_wide
owner_role: Cafe Steward
author: Ilya Marn
author_employee_id: EMP-CM-001
intended_audience: "Cafe Marte staff and corpus evaluators with staff access"
access_scope: staff
authority: canonical
status: current
version: "1.0"
issued_date: "Sol 4100"
approval_date: "Sol 4100"
approved_by: "Cafe Steward"
effective_date: "Sol 4102"
review_date: "Sol 4162"
relationships:
  - type: governs_access_for
    document_id: all_documents
    scope: Corpus access labels and caller-visible retrieval behaviour
---

# Document Control and Access Convention

> **Fiction notice.** Cafe Marte, Aurelia Commons, its roles, identifiers, records
> and dates are fictional and were invented for this corpus. Nothing in this
> document describes a real organization, person, place, product or practice. The
> access labels below are corpus test conventions, not real security controls and
> not security advice.

## 1. Purpose and scope

1.1 This convention establishes how controlled documents at Cafe Marte are
identified, labelled by status and authority, scoped for access, superseded or
amended, and how gaps in the record are handled.

1.2 It applies to every controlled document in the Cafe Marte document set,
whatever its department or access scope, and to the shared claims recorded in the
scenario ledger.

1.3 It establishes, in particular:

- the `CM` document prefix, the `CME` ledger prefix and the `CM-Qnn` query
  convention;
- the status labels `current`, `scheduled` and `superseded`;
- the authority labels `canonical`, `derived`, `anecdotal` and `promotional`, and
  the attribution rule that follows from them;
- the five capability scopes and the visibility lattice that relates them;
- the precedence of a scoped amendment over the base document it amends;
- the rule that unknown or missing facts are recorded and never inferred;
- approval, review and controlled-copy conventions; and
- the route for questions and escalation.

1.4 This convention does not set operational limits, prices, promotion terms,
people terms or supplier records. Those belong to the controlled documents for
their own areas. Where this convention and a scoped document differ on a local
procedure, the scoped document governs inside its stated scope. On identifier,
status, authority, access and precedence questions, this convention governs.

## 2. Document IDs, status and revision labels

2.1 Three identifier families are used, and they are not interchangeable:

| Family | Form | Applies to |
|---|---|---|
| Document | `CM-<AREA>-<NNN>` | Controlled documents |
| Ledger entry | `CME` + hyphen + `<NNN>` | Shared claims recorded in the scenario ledger |
| Query | `CM-Qnn` | Evaluation queries against the document set |

2.2 A document identifier uses the `CM-` prefix, a three-letter area code and a
three-digit sequence, for example a staff procedure in the counter area. Area
codes in use include `ADM`, `STF`, `PUB`, `FIN`, `HR` and `OPS`. An identifier is
unique within the corpus and is never reused, including after the document it
names is superseded.

2.3 Ledger entries use the `CME` prefix followed by a hyphen and three digits,
and are cited by number when a document relies on a shared claim. Query
identifiers use the `CM-Qnn` form and are not document identifiers.

2.4 Every controlled document carries exactly one status label. No other status
wording is to be used in front matter, headings or revision records.

| Status | Meaning |
|---|---|
| `current` | In force for the audience named by its access scope, as of its effective date. |
| `scheduled` | Approved and published, but not yet in force; its effective date is in the future. |
| `superseded` | Replaced in whole by a named successor document. A superseded document is retained for the record and is not operative. |

2.5 A revision that changes content but not status still increments the document
version and is entered in the revision record. A change of status is recorded as a
revision in its own right, with the effective date on which it takes effect. The
Status column in a revision record reports the document's status at the current
controlled copy, not its status on the issue date. A document issued before its
effective date may be shown as current at snapshot without a separate transition
row, provided its effective date is recorded.

2.6 Status describes a document, not a reader's view of it. A document may be
`current` and still be overridden, inside a stated scope, by an amendment held at
a different access scope. That situation is governed by Section 5 and does not by
itself make the base document `superseded`.

## 3. Authority labels and attribution

3.1 Every document, and every shared claim that a document relies on, carries
exactly one authority label:

| Authority | Meaning |
|---|---|
| `canonical` | Settles the fact it states. |
| `derived` | Computes from named canonical sources and states the inputs and the computation. |
| `anecdotal` | Records an observation without granting it authority over the fact observed. |
| `promotional` | Advertises an offer; it is attributed to its source and never asserted as canonical. |

3.2 A derived claim is only as strong as its inputs. It must name the canonical
documents it computes from, and it must not be presented as an independent source.

3.3 An anecdotal record may be accurate and still not settle a fact. It is cited
as an observation, with its author, date and context, and it is never silently
promoted to canonical truth.

3.4 A promotional claim is attributed as promotional wherever it is repeated. A
promotional figure is not an approved figure, and repeating it does not make it
one.

3.5 When sources conflict, an answer names the conflict and states the authority
of each side. It does not average the sides, choose the more convenient one, or
present a promotional or anecdotal claim as if it were canonical.

3.6 A claim that carries no authority label is unlabelled. It is not to be treated
as canonical until a controlled document or an accepted ledger entry labels it.

## 4. Capability scopes and visibility lattice

4.1 Five capability scopes are fixed: `public`, `staff`, `ops`, `hr` and
`finance`. Each controlled document declares one access scope in its front matter.

4.2 A caller sees a document only when the document's access scope appears in the
caller's permitted set. The sets are:

| Caller capability | May see |
|---|---|
| `public` | public documents only |
| `staff` | public and staff documents |
| `ops` | public, staff and ops documents |
| `hr` | public and hr documents |
| `finance` | public and finance documents |

4.3 The scopes are not a single ladder. `staff` and `ops` form an ascending
sequence over the public tier, so that `ops` includes everything `staff` includes.
`hr` and `finance` do not continue that sequence.

4.4 `hr` and `finance` are mutually disjoint. Neither sees the other's documents,
and neither sees the `staff` or `ops` tier. A holder of `hr` access sees the
public tier and the hr tier only; a holder of `finance` access sees the public
tier and the finance tier only.

4.5 `ops` does not see `hr` or `finance`. `staff` does not see `ops`, `hr` or
`finance`. No capability sees a tier that is not listed against it in 4.2.

4.6 Where a document's audience is narrower than its capability, the narrower
statement of audience governs within that capability; it does not widen the
lattice.

4.7 These access labels exist to test retrieval and answer behaviour in this
corpus. They are conventions, not real security controls, and nothing in this
section is security or access-control advice for any real system.

## 5. Amendment precedence and view-local truth

5.1 An amendment is a controlled document in its own right. It carries its own
identifier, status, authority, access scope and effective window, and it states
the base document it amends and the limits it changes.

5.2 An amendment overrides its base document only within the amendment's stated
scope and only for holders of the amendment's access scope. Outside that scope, or
for a reader who does not hold that access, the base document governs unchanged.

5.3 A base document is not automatically superseded by an amendment. It remains
`current` for the audience named by its own access scope, and it is not to be
described as superseded, withdrawn or wrong merely because an amendment exists.

5.4 Two readers may therefore hold different operative limits at the same time,
and both may be correct for their own view. This is a dual-current, view-local
model. An answer states which document it is answering from and at which access
scope.

5.5 An amendment applies only to the limits it names, for the window it states.
It is not extended by analogy to adjacent limits, to other documents or to dates
outside its window.

5.6 Where a reader holds both the base document and the amendment, the amendment
governs inside its scope and window, and the base governs everywhere else. The
base is not restated as incorrect; the two are read together.

5.7 This convention does not restate the operative values of any amendment. The
values live in the amendment itself, at the amendment's access scope, and are
read from there.

## 6. Unknowns, missing evidence and non-inference

6.1 An unknown is recorded as unresolved. It is not filled by estimate,
reconstruction, comparison with a similar record, or plausible assumption.

6.2 A working record may cite a certificate, attachment or other artifact by
identifier that is not present in the corpus. The identifier is cited as written;
the missing value is not transcribed, inferred or reconstructed, and its absence
is stated plainly.

6.3 The correct answer to a question that reaches a missing artifact is a partial
answer plus an explicit abstention. The supported record facts are given, and the
unknown part is named as not established.

6.4 An unresolved entry remains unresolved across revisions until an approved
source supplies the fact and the ledger entry and affected documents are updated
together. Silence in one document is not evidence that the fact is known
elsewhere.

6.5 Gaps are never repaired silently. A capability that cannot see a document
reports the limit of its view; it does not fill the gap from a neighbouring tier
or from inference.

## 7. Approval, review and controlled-copy conventions

7.1 Each controlled document has one accountable owner role. The owner role is
recorded in front matter as `owner_role`, and in-world approval is recorded as
`approved_by` against that role. Approval is by the accountable owner role, not by
whoever happened to draft the text.

7.2 Controlled documents use Sol-relative dates under the Marte Standard Sol
calendar. A document records its issue date, approval date, effective date and
review date. No month-and-day calendar is used, and Sol numbers are not converted
to one.

7.3 The effective date is the date from which the document is in force for its
audience. The review date is the date by which the owner role reviews the
document; it is a scheduled review point, not an automatic expiry.

7.4 A revision increments the version and is entered in the revision record with
its date, its summary and the approving owner role. Status changes, authority
changes and access-scope changes are revisions and are recorded, never made by
annotation, marginal note or verbal instruction.

7.5 The controlled copy of a document is its issued source in the document set.
Printed extracts, copied text and quoted fragments are uncontrolled and do not
carry status or authority on their own.

## 8. Questions and escalation

8.1 Questions about identifiers, status, authority, access scope or precedence
are governance questions and route to the Cafe Steward as the owner of this
convention.

8.2 Operational questions route to the owner of the relevant document. Current
staff routing is published in the current staff escalation directory; this
convention does not replace it.

8.3 Where two documents appear to conflict and neither the stated scope nor the
authority labels resolve the conflict, the conflict is recorded and escalated. It
is not resolved by choosing the more convenient side, and it is not resolved by a
reader outside the relevant access scope.

8.4 A question that falls outside the asker's capability is answered by stating
the limit of the view and, where appropriate, naming the route in 8.2. It is not
answered by disclosing content from a tier the asker does not hold.

## 9. Revision record

| Version | Date | Status | Summary | Approved by |
|---|---|---|---|---|
| 1.0 | Sol 4100 | current | Initial issue of the document control, authority, access and precedence convention. | Cafe Steward |

