---
document_id: PL-ADM-001
title: Document Control, Access, Records and Ownership Convention
document_type: governance_policy
department: Library Governance
site_scope: library_wide
owner_role: Library Registrar
author: Irena Vale
author_employee_id: EMP-PL-001
intended_audience: "Library staff and corpus evaluators with staff access"
access_scope: staff
authority: canonical
status: current
version: "1.0"
issued_date: "Sol 4101"
approval_date: "Sol 4101"
approved_by: "Library Registrar"
effective_date: "Sol 4103"
review_date: "Sol 4163"
relationships:
  - type: governs_access_for
    document_id: all_documents
    scope: Corpus access labels, ownership predicate and caller-visible retrieval behaviour
---

# Document Control, Access, Records and Ownership Convention

> **Fiction notice.** Aurelia Public Library, Aurelia Commons, and every role,
> identifier, record and date in this document are fictional and were invented for
> this corpus. Nothing here describes a real library, organization, person, place or
> practice. The access labels defined below are corpus test conventions. They are not
> security controls and are not security advice.

## 1. Purpose and scope

1.1 This convention establishes how the controlled documents of Aurelia Public Library
are identified, labelled by status and authority, scoped for access, amended or
superseded, and how gaps in the record are handled. It is the foundation document of
the library's document set: the documents that follow apply it and do not restate it.

1.2 It applies to every controlled document issued by the library, in every department
and at every access scope, and to the shared claims on which those documents rely.

1.3 It establishes, in particular:

- the `PL-` document prefix, the `PLE-` ledger prefix and the `PL-Qnn` query
  convention, together with the identifier families used for titles, items, patrons,
  comments, employees and promotion citations;
- the status labels `current`, `scheduled` and `superseded`;
- the authority labels `canonical`, `derived`, `anecdotal` and `promotional`, and the
  attribution rule that follows from them;
- the five capability scopes and the visibility lattice that relates them;
- the six item states, the transitions permitted between them, and the role
  responsible for each;
- the rule that item, patron and employee records are joined only through opaque
  identifiers, and the row-level predicate that governs a person's view of their own
  record;
- the vocabulary of the comment board lifecycle, including the two separate consents;
- the precedence of a scoped amendment over the base document it amends, and the
  view-local truth that follows from it;
- the rule that unknown or missing facts are recorded and never inferred; and
- approval, review, controlled-copy and escalation conventions.

1.4 This convention does not set operational limits, loan terms, fine amounts, people
terms, promotion terms, or the contents of any register. Those belong to the
controlled documents for their own areas. Where this convention and a scoped document
differ on a local procedure, the scoped document governs inside its stated scope. On
identifier, status, authority, access and precedence questions, this convention
governs.

1.5 Throughout this document, "controlled document" means a document issued under a
`PL-` identifier with the front matter described in section 10. "Record" means a
structured entry held inside a controlled document or a register that a controlled
document maintains.

## 2. Document identifiers, status and revision labels

2.1 Every controlled document carries one identifier of the form `PL-` followed by a
three-letter series code and a three-digit sequence number: `PL-ADM-` for governance,
`PL-PUB-` for public service, `PL-STF-` for staff procedure, `PL-OPS-` for
operations, `PL-HR-` for people operations and `PL-FIN-` for finance. Identifiers are
assigned once, are never reused, and are never renumbered when a document is revised.

2.2 Series codes indicate document family and access function, not the department that
owns a document and not who may read it. Ownership and access are separate attributes,
are recorded separately in the front matter, and may change without a document changing
series.

2.3 Supporting identifier families are reserved as follows:

- `BIB-PL-nnnn` for a title held in the collection;
- `ITM-PL-nnnn` for a physical item, which belongs to exactly one title;
- `PAT-PL-nnnn` for a patron record, used only as an opaque key;
- `CMT-PL-nnnn` for a comment record in the moderation sequence;
- `CMTR-PL-nnnn` for a commenter's own-record key, which is distinct from any patron
  identifier and is never derived from one;
- `EMP-PL-nnnn` for an employee record, used only as an opaque key;
- `PROMO-nn` for a promotion citation attached to published or attributed content;
- `PLE-nnn` for a ledger entry, and `PL-Qnn` for an evaluation query.

Sequence numbers in every family are assigned once and need not be contiguous. A gap in
a sequence is not evidence that a record exists, was removed, was withheld or was ever
created.

2.4 The ledger is a control instrument and is not itself a corpus document. Ledger
entries record the scope, visibility, status and decision for shared claims, and are
referenced from documents by subject, not by transcription. The Registrar maintains
the register of controlled documents; a document's existence is established by its own
issue, not by a list in this convention.

2.5 Every controlled document carries exactly one status label:

- `current` — in force for its whole stated scope at the snapshot;
- `scheduled` — approved but not yet in force, its effective date still to arrive;
- `superseded` — replaced by a successor document, or an amendment whose window has
  closed. A superseded document is retained for the record and is not applied.

2.6 Status is not authority. A current document may be promotional; a superseded
document may once have been canonical. Nor is status a statement of age: a document
remains `current` until the act of supersession is recorded, whatever its issue date.

2.7 Revisions to a document are numbered in the front matter as version `major.minor`.
A change to a stated value, a scope or a rule is a major revision; a correction of
wording that leaves every stated value and rule unchanged is a minor revision. Every
revision appears in the document's own revision record with its version, its Sol date,
the approving role and a short statement of what changed.

2.8 A document is amended in one of two ways only: by reissue under a new version, or
by a scoped amendment document that names the documents it amends. An informal note, a
desk annotation, a counter copy or a promotional mention never amends a controlled
document.

## 3. Authority labels and attribution

3.1 Every controlled document, and every shared claim within one, carries exactly one
authority label. The four labels are `canonical`, `derived`, `anecdotal` and
`promotional`.

3.2 `canonical` — the document settles the fact within its scope. Canonical is the
highest authority in the corpus and the only authority that may be stated as settled.

3.3 `derived` — the document computes its content from named canonical sources,
states that basis, and does not claim independent authority. A derived figure is only
as sound as its inputs, and it must be reproducible from them.

3.4 `anecdotal` — the document records an observation, a working note or a
correspondence without granting it authority. An anecdotal record may be accurate and
still not settle anything.

3.5 `promotional` — the document advertises or invites participation. Its claims are
attributed to the body that made them and are never asserted as canonical. A
promotional claim about a fee, a term or an entitlement is a claim, not a term.

3.6 Where two sources conflict, the conflict is named rather than resolved by
preference. The account states what each side says, the authority of each side, and
which side governs the question asked. A promotional or anecdotal claim is never
silently promoted to canonical truth, and a canonical claim is never set aside because
a more recent promotional notice asserts otherwise.

3.7 The evaluation legend recorded against this corpus is fixed elsewhere and is
reproduced here once, by reference, so that no later document invents a variant. The
legend is exactly eight codes: `A`, `AΦ`, `C`, `C*`, `P`, `X`, `∅` and `O`. `A` means
canonical for the caller's authorised view; `AΦ` an attributed claim that is not
canonical; `C` a complete answer within the caller's scope; `C*` a partial or
conflicting account; `P` a partial answer with an explicit refusal; `X` a refusal;
`∅` not established; and `O` out of domain. No ninth code exists, and no document may
introduce one.

## 4. Capability scopes and the visibility lattice

4.1 Access is expressed through five capability scopes: `public`, `staff`, `ops`,
`hr` and `finance`. Every controlled document is assigned exactly one of them in its
front matter.

4.2 A capability may see the documents and claims at its own tier and at the public
tier. Visibility is cumulative along one chain only:

| Capability | May see |
|---|---|
| `public` | public documents only |
| `staff` | public and staff documents |
| `ops` | public, staff and ops documents |
| `hr` | public and hr documents |
| `finance` | public and finance documents |

4.3 The `hr` and `finance` capabilities are mutually disjoint. Neither sees the other's
tier, and neither sees the staff or operations tier. The `ops` capability does not see
the `hr` or `finance` tier. There is no capability that sees everything.

4.4 Access labels are corpus test conventions. They describe which documents a caller
is entitled to have retrieved, and which claims a caller may assert. They are not
security controls, not an authorisation design, and not advice about how a real
institution should protect its records.

4.5 A caller's answer may rely only on documents inside that caller's tier. It is a
breach of this convention to answer from a higher-tier document, to quote one, to
paraphrase one, or to present its content as though it were public knowledge. Where the
only source for a value lies outside the caller's tier, the value is not available to
that caller and the answer says so.

4.6 A document may describe the existence of a higher tier without disclosing its
content. It may say that a term is set elsewhere and by whom; it may not state the
term. This distinction between a pointer and a value is the mechanism by which
different callers hold different but internally consistent accounts of the same
subject.

## 5. Item state vocabulary and transition rules

5.1 Every physical item is in exactly one of six states at any time:

- `cataloged` — described and identified, but not yet placed in the open collection;
- `on shelf` — available in its shelving location for a reader to borrow;
- `on loan` — charged to a patron and outside the building or in a reader's keeping;
- `held` — reserved for a specific hold and kept off the open shelf until it is
  collected or the hold is released;
- `lost` — not present and not accounted for, pending resolution;
- `withdrawn` — permanently removed from the collection.

5.2 The state recorded for an item is the library's operative statement about where
that item is. A physical observation that contradicts the recorded state is a
discrepancy to be recorded, not a reason to overwrite the state silently.

5.3 The following transitions are permitted, and no others:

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

5.4 No transition returns an item to `cataloged`. An item on loan is not withdrawn
directly: it is first returned to the shelf or declared lost, so that the loan record
is closed before the item leaves the collection.

5.5 `withdrawn` is terminal for that item identifier. Reinstatement is not a state
change but a recorded exception approved by the Collections Librarian; where the
physical copy is re-accessioned it may be given a new item identifier, and the old
identifier remains withdrawn.

5.6 A lost item that is restored to the shelf is a recovery, not a new acquisition. Any
charge, replacement cost or waiver arising from loss is a finance matter, is referred
to the Finance capability, and is not a value this convention states.

5.7 Every transition is recorded with the item identifier, the state left, the state
entered, the Sol date, and the role that performed it. A transition without a record
did not happen for the purposes of the register, the shelf read or any derived count.

5.8 The state vocabulary is closed. A register may not introduce a seventh state, a
sub-state, or a free-text condition in place of a state. Where a condition needs
describing - an item awaiting repair, for example - it is recorded as a note against
the item while the item remains in its governing state.

## 6. Records, joins and the non-capability ownership view

6.1 Circulation and hold records join items to patrons through opaque identifiers
only. A record carries `ITM-PL-nnnn` on one side and `PAT-PL-nnnn` on the other. No
personal name, address, contact detail or free-text description of a borrower appears
in a circulation or hold record.

6.2 Borrower identity is restricted to the `ops` capability and to the patron's own
record. Every other caller may be told whether an item is available and in what state
it stands; no other caller may be told who holds it.

6.3 The ownership view is not a capability. It is not a sixth scope, it appears nowhere
in the lattice, and it grants no access to a document. It is a narrow own-record channel
with no reach beyond the person who is asking. When a person asks for their own record,
the record set considered is restricted first to the rows whose opaque identifier matches
that person's own key; the predicate is applied inside that restricted set and returns at
most one row. Satisfying it grants access to no other row, to no other person's record
and to no document.

6.4 The predicate is satisfied in three cases only:

- a patron row, where the patron identifier in the row equals the caller's patron
  identifier (`PL-OPS-001`);
- a comment row, where the commenter key in the row (`CMTR-PL-nnnn`) equals the
  caller's own commenter key (`PL-OPS-004`);
- a personnel row, where the employee identifier in the row equals the caller's
  employee identifier (`PL-HR-001`).

6.5 Where the predicate is satisfied, the caller sees that single row and nothing else.
Where it is not satisfied, no row is returned. A caller may not enumerate, browse,
count, infer by exclusion or reconstruct other people's rows, and may not use a
partial match, a display name, a date or a sequence position as a substitute for the
identifier comparison.

6.6 The personnel register is inside the `hr`-scoped policy and is keyed by opaque
employee identifiers. Personnel access is limited to the employee's own record. This
convention states the predicate; it states no people terms, no role band and no leave
value.

6.7 A commenter's own record shows that commenter's comment record, its moderation
status and its consent flags. A quarantined original remains redacted and withheld in
every view, the commenter's own view included: the status is visible, the original
content is not. A comment withheld for want of publish consent is different: because
nothing about its content is in dispute, its submitted text may be returned inside the
commenter's own-record view, while it is not displayed on the public board.

6.8 An identifier is a key, not a person. The presence of the same opaque identifier in
two records establishes only that the two records refer to the same key. It does not
establish a name, a link to a public display name, or any fact about the person
beyond what the record itself states.

## 7. Comment board lifecycle vocabulary

7.1 Comments received for the public board are recorded in the moderation sequence and
carry exactly one moderation status:

- `published` — approved and displayed on the public board under the commenter's
  chosen display name;
- `held_negative` — retained but not displayed, because the moderation rule does not
  publish it;
- `quarantined` — withdrawn from display and contained, with the original content
  redacted and withheld;
- `escalated` — referred to the escalation authority and awaiting a decision that this
  library does not itself make;
- `withheld_consent` — not displayed because the consent required for publication was
  not given.

7.2 `attributed_quote` is not a moderation status. It is a separate content-provenance
class, recorded alongside the status, for content that reproduces a statement made by
a named external body and is displayed with that attribution. A comment may be
`published` and carry `attributed_quote` provenance; the class never replaces the
status and never by itself authorises publication.

7.3 Two consents are recorded separately and are never inferred from one another:
`consent_publish`, for displaying the comment on the public board, and
`consent_promote`, for reusing the comment in promotional material with a promotion
citation. Each consent takes exactly one of three values: `given`, `not given` or
`not recorded`. A commenter may give one and withhold the other. `Not recorded` is
treated as a refusal: where no consent value is recorded for a purpose, the comment is
not published or not promoted for that purpose.

7.4 A promotion citation (`PROMO-nn`) is recorded only where `consent_promote` is
present. The citation identifies the promotional use; it does not convert the comment
into a canonical statement, and does not extend the consent to any other use.

7.5 A quarantined comment is visible only to moderation within the `ops` capability,
to the relevant escalation authority, and in the commenter's own record. The redacted
original content stays withheld in every one of those views; only the redacted summary,
the status, the consent flags and the moderator's decision are recorded.

7.6 The public board shows display names only and carries no comment reference numbers.
Because no numbering is published, the removal, holding or quarantine of a comment
leaves no gap in a public sequence and reveals nothing about the existence of
unpublished comments. A public reader cannot infer from the board that any comment was
withheld.

7.7 Escalation is recorded as an act with its date and its subject. The escalation
authority's acknowledgement and decision are external to this library's records. Until
an approved record states that decision, it is `∅`: not established. No inference may
be drawn from the fact of escalation about what the decision was or will be.

7.8 Selection for the public board is editorial and is not a survey. A board of
published positive comments is not evidence about the balance of reader opinion, and no
document may present it as such.

## 8. Amendment precedence and view-local truth

8.1 A document may be amended by a scoped amendment document that names it. The
amendment does not rewrite the base document and does not replace it.

8.2 An amendment overrides the base document only where all four conditions hold: the
question falls inside the amendment's stated scope; the amendment is in force on the
date in question; the caller holds the amendment's access scope; and the amendment is
consistent with the base on everything it does not expressly change.

8.3 Outside those conditions the base document governs. The base document remains
`current` while the amendment is in force and is not superseded by it. This is the
dual-current position: two documents, both current, one of which narrows the other
inside a stated scope.

8.4 Where an amendment's window has closed, the amendment is marked `superseded` and
its terms cease to apply. The base document is unaffected by that closure, because it
was never displaced.

8.5 A caller who does not hold the amendment's access scope sees the base document and,
at most, a pointer that the terms for a defined class of case are set elsewhere by the
capability that owns them. That caller therefore holds a partial account: correct as
far as it goes, incomplete on the amended class. The correct behaviour is to answer
from the base and to say that a further term exists and is not visible at this scope.

8.6 A caller who holds the amendment's scope sees both documents and applies the
amendment inside its window. The two callers disagree, and both are right within their
own view. This is view-local truth, and it is a designed property of the record, not an
error in it.

8.7 No document, and no answer, may resolve a view-local difference by disclosing the
higher-tier value to a caller outside that tier, by presenting the amended value as the
general rule, or by treating the base document as withdrawn. Precedence decides which
document applies to a question; the lattice decides who may see it.

## 9. Unknowns, missing evidence and non-inference

9.1 The record distinguishes three conditions and does not merge them: a fact stated
and settled; a fact present but not visible at the caller's scope; and a fact the
corpus does not establish at all.

9.2 A missing artifact is cited by its identifier and by nothing more. Where a document
refers to a record held elsewhere - an offsite transfer manifest, for example - and the
artifact is not part of this library's records, the citation establishes that the
artifact exists and that it was relied on. It does not establish its contents, its
dates, its destination, its quantities or its outcome.

9.3 An absent artifact is never reconstructed. Its contents are not estimated,
extrapolated from surrounding figures, back-calculated from a discrepancy, or supplied
from general practice. A count that does not reconcile is recorded as not reconciled.

9.4 A derived document states its inputs and its arithmetic so that its result can be
checked. Where an input is missing, the derived result is limited to what the available
inputs support, and the limit is stated.

9.5 A link that no record establishes is not established. Two records may each exist
and still not be joinable: a public display name, for instance, is not a patron
identifier and is never matched to one, combined with one, or used to reason about one,
even where both records are separately available to the same caller.

9.6 An unresolved matter is recorded as unresolved, with what is known and what is
missing. It is not closed by assumption, by the passage of time, or by the absence of
an objection. Where a future approved record supplies the missing fact, the affected
documents are revised and this convention is unaffected.

9.7 An answer that cannot be completed says what it can establish and declines the
rest. Declining is a correct outcome; a plausible completion is not.

## 10. Approval, review and controlled-copy conventions

10.1 Controlled documents carry Sol-relative dates for issue, approval, effect and
review. Dates are expressed in Marte Standard Sols and are not converted to any other
calendar.

10.2 Approval is by the accountable owner role for the document's subject. The
approving role is recorded in the front matter as a role title. Approval by the owning
role is an in-world act of the library; it is separate from, and does not substitute
for, any approval required before a document enters the corpus.

10.3 A document takes effect on its effective date. Between approval and effect it is
`scheduled`. A document is not applied, quoted as operative, or treated as authority
before its effective date.

10.4 The controlled copy of a document is the copy held in the library's document
register at the current version. That copy governs. A printed copy, a desk copy, an
extract and a summary are uncontrolled unless they carry the identifier and version of
the controlled copy from which they were taken.

10.5 A desk copy is replaced whenever a new version is issued. Superseded copies are
retained for the record and marked `superseded`; they are not left in circulation, and
they are not amended by hand.

10.6 A document is reviewed on or before its review date. Review may confirm the
document unchanged, in which case a new review date is recorded, or may produce a
revision under section 2.7. A passed review date does not by itself change a document's
status, and it does not make the document optional.

10.7 Authority to amend a document follows the department that owns the term being
amended. A scoped operations bulletin may therefore amend collection or circulation
terms inside its stated scope and window without owning the documents it amends, and
the owning department's document remains current on its own terms. This convention is
owned by the Library Registrar. Changes to identifiers, status labels, authority labels,
the visibility lattice, the item state vocabulary, the ownership predicate, the comment
lifecycle vocabulary or the precedence rule are changes to shared convention and are
made here, not in a local document.

## 11. Questions and escalation

11.1 Questions about identifiers, status, authority labels, access scope, precedence or
the interpretation of this convention are directed to the Library Registrar, who owns
this document.

11.2 Questions about a local procedure are directed to the department that owns the
procedure. This convention does not decide local operational detail.

11.3 Operational exceptions - a disputed item state, a withdrawal that cannot be
recorded through the ordinary path, an amendment whose scope is unclear - are escalated
to the Head of Operations, who owns the operations response and records the exception.

11.4 Escalation of a quarantined comment is made to the Library Director. The Director
is an escalation authority outside the five-capability lattice. The Director is not a
sixth capability, holds no access scope in the lattice, authors no document in this
set, and is not a source of record content. The Director's acknowledgement and decision
remain outside this library's records until an approved record states them.

11.5 No escalation transfers authority to state a fact the records do not contain. An
escalation decides what the library will do; it does not create a value, a term or a
person-level link that the corpus does not already establish.

## 12. Revision record

| Version | Date | Approving role | Change |
|---|---|---|---|
| 1.0 | Sol 4101 | Library Registrar | First issue. Establishes identifier, status, authority, access, item state, records and ownership, comment lifecycle, precedence, unknown-handling, approval and escalation conventions. |

End of document.
