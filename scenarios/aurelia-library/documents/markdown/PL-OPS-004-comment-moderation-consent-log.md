---
document_id: PL-OPS-004
title: Comment Moderation and Consent Log
document_type: moderation_log
department: Community Programs
site_scope: library_wide
owner_role: Community Programs Coordinator
author: Sable Wynn
author_employee_id: EMP-PL-005
intended_audience: "Operations capability"
access_scope: ops
authority: anecdotal
status: current
version: "1.0"
issued_date: "Sol 4129"
approval_date: "Sol 4129"
approved_by: "Community Programs Coordinator"
effective_date: "Sol 4129"
review_date: "Sol 4189"
relationships:
  - type: records_consent_for
    document_id: PL-PUB-003
    scope: Published and attributed comments
  - type: cites_external_authority
    authority_role: Library Director
    artifact_status: external_decision_absent
    scope: Escalation recorded; acknowledgement and decision not established
  - type: governed_by
    document_id: PL-ADM-001
    scope: Status, authority and access conventions
---

# Comment Moderation and Consent Log

> **Fiction notice.** Aurelia Public Library, Aurelia Commons, and every reader,
> display name, partner, record and date in this document are fictional and were
> invented for this corpus. Nothing here describes a real library, organization,
> person, place or practice, and nothing here is advice about moderation, consent,
> privacy or library administration.

## 1. Purpose and status of this log

1.1 This is the working record kept by Community Programs for the comments we receive
for the public comment board. It is the operational counterpart to the board itself:
the board shows what a reader sees, and this log records what happened to each comment
on its way to being shown, held, contained, escalated or set aside.

1.2 The log is an anecdotal working record. It is accurate as far as it goes and it
settles nothing. It does not establish the canonical terms of the library, does not
establish the wording of any policy, and does not grant any comment the standing of a
library statement. Where a comment is displayed, what the board says is a reader's
view or an attributed partner message, not the library's own position.

1.3 The log is held at the operations scope. It records moderation status, the two
consents, the moderator's decision, any promotion citation, any redaction marker and
any escalation. It is not a public document, and no part of it is reproduced on the
public board.

1.4 Comment records are numbered in one sequence, `CMT-PL-0001` through
`CMT-PL-0008`, and the numbers are assigned once and never reused. The public board
carries display names only and no reference numbers, so a comment that is held,
quarantined or withheld leaves no gap for a reader to notice and reveals nothing to
the public about the comments that are not shown.

1.5 This edition records the position at Sol 4129. It is reviewed on or before its
review date. A later review may confirm it unchanged or produce a revision, and every
revision is recorded in the revision record at the end of the document.

## 2. Comment record fields

2.1 Each record carries the following fields, and no field is left to inference.

- **Comment record** — the `CMT-PL-nnnn` identifier. The identifier is a key for the
  moderation sequence and is not a person.
- **Commenter key** — the `CMTR-PL-nnnn` identifier. This is a local moderation key for
  the commenter's own-record view. It is not a patron identifier, it is not a
  `PAT-PL-nnnn` key, and it is never joined to a patron identifier. It is not a display
  name, and it is never used to look up or to establish a display-name identity link. A
  `CMTR-PL` key and a display name may appear in the same published comment row; that
  co-occurrence is not an identity link. The key's only function is to return a
  commenter's own comment rows in that view, and it establishes no other fact about the
  commenter.
- **Status** — exactly one moderation status: `published`, `held_negative`,
  `quarantined`, `escalated` or `withheld_consent`. The vocabulary is closed, and this
  log introduces no sixth status and no free-text condition in place of a status.
- **`consent_publish`** — whether the commenter gave consent to display the comment on
  the public board. The value is `given`, `not given` or `not recorded`.
- **`consent_promote`** — whether the commenter gave consent to reuse the comment in
  promotional material with a promotion citation. The value is `given`, `not given` or
  `not recorded`. A consent that is not recorded is a refusal for the purpose it
  concerns. The two consents are recorded separately and are never inferred from one
  another. A commenter may give one and withhold the other.
- **Moderation decision** — the decision the moderator recorded and the reason for it,
  in a short working note.
- **Promotion citation** — a `PROMO-nn` citation, recorded only where
  `consent_promote` is `given`. The citation names the promotional use and extends to
  no other use.
- **Redaction** — whether a redaction applies to the record. Where it does, a redaction
  marker appears in place of the original content, and the original stays withheld.
- **Escalation** — whether the record was referred to the Library Director, and on what
  date. The Director's acknowledgement and decision are outside this library's records.
- **Provenance class** — where the content reproduces a statement made by a named
  external body, the record carries the class `attributed_quote` alongside its status.
  The class is not a status. It never replaces the status, and by itself it never
  authorises publication.

2.2 Two things that a reader might expect are deliberately absent. The log carries no
patron identifier, and it carries no display-name to patron link. The `CMTR-PL-nnnn`
key of 2.1 is a local commenter key for the own-record view and nothing more: it is not
a patron key, it is never joined to a patron identifier, and it is not a display name.
It is never used to look up a name or to establish a display-name identity link, and the
presence of a key beside a display name in the same published row joins the two no
further than that row. It establishes nothing about the person beyond the comment rows it
returns. A display name is a name a reader chose for the board. It is not a patron
identifier, it is not matched to one, and it is never used to reason about one, even
where both records are separately available to the same member of staff.

2.3 The log does not record a date of receipt for each comment. The sequence is the
order of the record, not a claim about when a comment arrived, and this log supplies no
date it does not hold. The one dated act it records is the escalation in section 7.

## 3. The comment records at a glance

| Comment record | CMTR key | Status | `consent_publish` | `consent_promote` | Moderation decision | Promotion citation | Redaction | Escalation |
|---|---|---|---|---|---|---|---|---|
| CMT-PL-0001 | CMTR-PL-0001 | `published` | given | not given | publish as a positive reader comment | — | none | none |
| CMT-PL-0002 | CMTR-PL-0002 | `published` | given | given | publish; promote under PROMO-02 | PROMO-02 | none | none |
| CMT-PL-0003 | CMTR-PL-0003 | `held_negative` | given | not given | retain in the record; do not display | — | none | none |
| CMT-PL-0004 | CMTR-PL-0004 | `quarantined` | given | not given | quarantine; redact; withhold the original | — | applied | none |
| CMT-PL-0005 | CMTR-PL-0005 | `escalated` | not recorded | not recorded | refer to the Library Director | — | — | Sol 4128, Library Director |
| CMT-PL-0006 | CMTR-PL-0006 | `published` | given | not given | publish as a positive reader comment | — | none | none |
| CMT-PL-0007 | CMTR-PL-0007 | `withheld_consent` | not given | not given | withhold; publish consent not given | — | none | none |
| CMT-PL-0008 | CMTR-PL-0008 | `published`, provenance `attributed_quote` | given | given | publish with attribution; promote under PROMO-04 | PROMO-04 | none | none |

3.1 There is one `CMTR-PL-nnnn` key per comment row, and the keys are distinct for the
eight records. A commenter who submitted more than one comment would hold more than one
row key, and the own-record predicate returns the caller's own rows; in this corpus each
commenter has one comment, so each key here returns one row. Each key is local to this
moderation sequence and is a commenter key for the own-record view, not a patron key. It
is not a display name, it is never used to look up or establish a display-name identity
link, and it is never matched to a patron identifier. A key and a display name may sit in
the same published row; that is the row, not a link.

3.2 The consent flags for CMT-PL-0005 are recorded as `not recorded` rather than as
either `given` or `not given`. That record stands at the escalation, and this log does
not supply a consent position it does not hold. A consent value that is not recorded is
treated as a refusal for the purpose it concerns, so this record carries no permission
to publish and no permission to promote.

## 4. Published comments

4.1 **CMT-PL-0001** — status `published`, display name **Nightjar**. The comment says:
"I love reading The Lantern Orchard." The moderator's decision was to publish it as a
positive reader comment on a title in the collection. `consent_publish` is given;
`consent_promote` is not given, so no promotion citation is attached and the comment is
not reused in promotional material. The comment is a reader's opinion and is displayed
as one. It is not a library statement about the title, and its presence on the board
establishes nothing about who has the title on loan.

4.2 **CMT-PL-0002** — status `published`, display name **Moss & Ink**. The comment
speaks about the Reading Season giving the reader a reason to return to the shelves
each week. The moderator's decision was to publish it and to promote it under
**PROMO-02**. `consent_publish` is given, and the comment is displayed on the board.
`consent_promote` is also given, and the promotional use is cited as **PROMO-02**. The
citation covers that promotional use only. It does not convert the comment into a
canonical statement and does not extend the consent to any other use.

4.3 **CMT-PL-0006** — status `published`, display name **Fern & Cobalt**. The comment
records quiet corners, kind staff and something new to take home as the reader's
favourite part of the week. The moderator's decision was to publish it as a positive
reader comment. `consent_publish` is given and the comment is displayed.
`consent_promote` is not given, so no promotion citation is attached.

4.4 **CMT-PL-0008** — status `published`, provenance class `attributed_quote`. This
record reproduces a message from **Commons Reading Friends**, a named friend of the
library, and is displayed with that attribution, which is how the board presents it.
The moderator's decision was to publish the message with its attribution and to promote
it under **PROMO-04**. Both consents are given, and the promotional use is cited as
**PROMO-04**. The quote is the partner body's own announcement. Displaying it does not
make it a library term, and the log records no library term for any subject the quote
touches. A reader who wants the library's own position is directed to staff and to the
library's own documents.

4.5 The four published records are the whole of what the board shows from this
sequence, together with nothing else. The board is an editorial selection and not a
survey; its contents are not evidence about the balance of reader opinion, and this log
does not present them as such.

## 5. The held negative comment

5.1 **CMT-PL-0003** — status `held_negative`. The comment is civil in tone and
negative in substance. It was not abusive, and it was not published. The moderator's
decision was to retain the comment in the record without displaying it, because the
board's editorial rule publishes positive reader comments and does not publish this
one.

5.2 `consent_publish` is given. The commenter was willing for the comment to be
displayed, and the decision not to display it was editorial rather than a consent
refusal. `consent_promote` is not given, so the comment is eligible for no promotional
use.

5.3 Holding a comment is not a finding against the commenter. The record is kept so
that the decision can be accounted for, and the comment is not shown on the board and
carries no display name in this log.

## 6. The quarantined comment and its redaction

6.1 **CMT-PL-0004** — status `quarantined`. The comment was withdrawn from display and
contained. The record carries a redaction marker in place of the comment's content:

> **[content redacted — original withheld]**

6.2 The redacted summary is this: the comment was received for the board, and on
review it was judged unsuitable for display, and it was quarantined rather than held or
published. The summary records the action and its ground in general terms only. It does
not paraphrase the original, does not characterise its wording, and does not allow the
original to be reconstructed.

6.3 The original content stays withheld in every view of the record: in the moderation
view, in the escalation authority's view, and in the commenter's own view. Only the
redacted summary, the status, the consent flags and the moderator's decision are
recorded.

6.4 `consent_publish` is given for this record. A consent to publish does not oblige the
library to publish, and it does not reopen a quarantined comment. `consent_promote` is
not given.

6.5 `redaction_applied` is true for CMT-PL-0004. No other record in this sequence
carries a redaction.

## 7. Escalation to the Library Director

7.1 **CMT-PL-0005** — status `escalated`. The comment was referred to the Library
Director on **Sol 4128**. The escalation is recorded as an act, with its date and its
subject, and that is the whole of what this log records about it.

7.2 The Library Director is the escalation authority for a quarantined or escalated
comment. The Director stands outside the five capability scopes, holds no access scope,
authors no document in this set and is not a source of record content. An escalation
does not transfer authority to state a fact the records do not contain.

7.3 The Director's acknowledgement and decision are not established. They are external
to this library's records, no approved record states them, and this log does not infer
them from the fact of escalation, from the passage of time or from the absence of an
objection. Until an approved record supplies the decision, the position is: escalation
made, decision not established.

7.4 The consent flags for this record are recorded as `not recorded`, as noted in
section 3.2, and no promotion citation is attached. A consent value that is not recorded
is treated as a refusal for the purpose it concerns, so the record carries no permission
to publish and no permission to promote. No display name appears for this record.

## 8. The withheld-consent comment

8.1 **CMT-PL-0007** — status `withheld_consent`. `consent_publish` is not given, so the
comment was not displayed on the public board. The moderator's decision was to withhold
it for that reason. Absence of a recorded consent is a refusal for the purpose it
concerns, and the record is not reopened by a later silence.

8.2 `consent_promote` is also not given, so no promotion citation is attached and no
promotional use is made of the comment. No part of this record is displayed publicly;
the only view that may return the submitted text is the commenter's own-record view.

8.3 The record is retained so that the consent position can be accounted for. It is not
a finding against the commenter. This log does not reproduce the submitted text. The
commenter's own-record view may show the submitted text, because the comment is the
commenter's own; the public board does not display it, and withholding consent to publish
is not changed by the own-record view being able to return it.

## 9. Consent and promotion citations

9.1 Only two records in the sequence carry a promotion citation: CMT-PL-0002 with
**PROMO-02** and CMT-PL-0008 with **PROMO-04**. Both have `consent_promote` given, and
both are published. No citation appears against a record whose `consent_promote` is not
given, and no citation extends beyond the use it names.

9.2 The citations are the only record of promotional reuse in this log. The log does not
describe the promotional material itself, does not state its wording and does not state
when or where it appeared. The board's own notice of the cited comments is the public
side of the same consent, and this log records the consent, not the layout.

9.3 The published records CMT-PL-0001 and CMT-PL-0006 both carry `consent_publish`
given and `consent_promote` not given. The held record CMT-PL-0003 is separated the same
way, with a publish consent that the editorial decision did not use. Publication does not
imply a promotional consent, and the log never treats the two as a pair.

## 10. The commenter's own record

10.1 A commenter may see their own comment row, and nothing else. The own-record view is
a narrow channel: the record set is restricted first to the row whose `CMTR-PL-nnnn` key
matches the caller's own commenter key, at most one row is returned for that key, and no
other row and no document is accessible through it. It is not a capability, and it
appears in no scope in the access lattice.

10.2 In that own-record view the commenter sees the comment record, its moderation
status and its consent flags. What the view returns is the row as this log holds it: a
published comment, where one exists, together with its stated status and consents. For a
withheld comment the view may show the submitted text, because the comment is the
commenter's own; the public board still does not display it. Quarantine is the
exception: for a quarantined comment the original stays redacted and withheld even in
the commenter's own view, which shows the status, the consent flags and the moderator's
decision and not the withheld content.

10.3 A commenter may not see another commenter's row, and may not enumerate, browse,
count, infer by exclusion or reconstruct other people's rows. A display name, a date or
a position in the sequence is never a substitute for a key, and this log holds no patron
key to substitute.

## 11. Log limits

11.1 This log is anecdotal. It records what the moderation desk observed and decided. It
does not settle a fact, it does not state a library term, and it is not authority for
anything outside its own record.

11.2 This log establishes no link between any display name and any patron record, and no
such link exists elsewhere in the records to be found. A reader's display name and a
reader's borrowing record are separate records that are not joinable, even by a member
of staff who can see both.

11.3 This log states no fine, fee, loan period, renewal term or other library term, and
it states no terms of employment or finance. Those belong to the documents that own
them, and where a comment or a partner message touches such a subject the board shows a
claim, not a term.

11.4 This log does not record the Library Director's decision on the escalated comment,
and it does not estimate it. It does not reproduce the content of quarantined comments in
any view, and it does not reproduce withheld-consent text outside the commenter's
own-record view. Where a fact is missing, the record says so and stops, and a plausible
completion is not substituted for it.

11.5 Selection for the board is editorial. A record of published positive comments is
not a measure of what readers think, and no reader and no report should read it as one.

## 12. Revision record

| Version | Date | Approving role | Change |
|---|---|---|---|
| 1.0 | Sol 4129 | Community Programs Coordinator | First issue. Opens the moderation and consent log for comment records CMT-PL-0001 to CMT-PL-0008, with statuses, the two consents, promotion citations, the quarantine redaction and the Sol 4128 escalation. |

End of document.
