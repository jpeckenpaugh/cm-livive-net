---
document_id: CH-OPS-001
title: Comment Moderation, Consent and Escalation Log
document_type: moderation_log
department: Communications
site_scope: city_hall
owner_role: Community Moderator
author: Nadia Sorrel
author_employee_id: EMP-CH-007
intended_audience: "Operations capability, relevant authority and commenter own-record view"
access_scope: ops
authority: canonical
status: current
version: "1.2"
issued_date: "Sol 4129"
approval_date: "Sol 4129"
approved_by: Community Moderator
effective_date: "Sol 4129"
review_date: "Sol 4139"
relationships:
  - type: projects_to
    document_id: CH-PUB-004
    scope: Published positive comments and attributed promotion quotes only
  - type: governed_by
    document_id: CH-ORD-001
    scope: Public-comment moderation duty
  - type: governed_by
    document_id: CH-ADM-001
    scope: Comment lifecycle, own-record predicate and access conventions
---

# Comment Moderation, Consent and Escalation Log

| Control | Entry |
|---|---|
| Document ID | CH-OPS-001 |
| Owner | Community Moderator, Communications |
| Access scope | ops |
| Authority | canonical |
| Status | current |
| Version | 1.2 |
| Issued | Sol 4129 |
| Effective | Sol 4129 |
| Review | Sol 4139 |

## Fiction notice

Aurelia City Hall, its offices, roles, employee identifiers, departments, records,
documents, commenter identifiers and dates are fictional and were invented for this
corpus. They do not describe a real institution, and no name, figure or date in this
document should be read as real-world guidance or operational instruction. Comment
display names recorded here are pseudonyms.

The access labels used across City Hall documents — `public`, `staff`, `ops`, `hr`
and `finance` — are corpus test conventions for retrieval evaluation. They are not
real security controls or classifications, and nothing in this document should be
implemented as one.

## 1. Log purpose and scope

This is the owning operational record for the comment lifecycle of the city's public
comment channel. It records, for every internal comment taken in by moderation, the
comment's internal identifier, the display name it was submitted under, its opaque
commenter identifier, its moderation status, its publish and promote consent flags,
the moderator decision, any redaction, any promotion citation and any escalation.

This log is `ops`-only, and its authority is `canonical` for its own recorded
events. It is an operational record under the City Hall document-control convention:
it is authoritative for the entries it actually contains, for the dates and decisions
it states, and for nothing beyond them. It does not create policy, does not amend the
Civic Administration and Public Realm Ordinance, and does not settle a rule. Where
this log records how a rule was applied in one case, the governing document remains
the source of the rule.

The public projection of this log is the Resident Comment Board (`CH-PUB-004`,
public, anecdotal). That board carries only the published positive comments and the
separate attributed promotion-quote block. It does not reproduce this log's internal
identifiers, consent flags, moderator decisions, redactions, escalation states or
sealed identity fields.

This log states civic administration and comment moderation only. It makes no
statement about the position, adjacency, surroundings or transport service of City
Hall or of any other place, and no cross-entity geographic claim is made or implied
here.

## 2. Comment intake fields

Each internal comment is recorded as a row with the following fields:

| Field | Meaning |
|---|---|
| Internal comment ID | The `K-CH-` identifier assigned at intake; used within moderation only |
| Display name | The pseudonym under which the submission was made, as supplied by the commenter |
| Commenter ID | The opaque `CMT-CH-` identifier used to reference the commenter without exposing sealed identity |
| Status | The current moderation status: `published`, `held` or `quarantined` |
| Publish consent | Whether the commenter consented to publication of the comment |
| Promote consent | Whether the commenter consented to promotional use of the comment |
| Moderator decision | The decision recorded by moderation for the submission |
| Redaction | Whether editorial content was removed before any publication |
| Promotion citation | The citation under which promotion was approved, if any |
| Escalation | Any escalation of the case to the civic authority, and its recorded state |

Identifiers are internal to moderation. Internal `K-CH-` identifiers never become
public post numbers, and this log records no public post number. Public post
numbering is independent of internal intake order and contiguous over the comments
the public board publishes, so the public sequence neither reveals a held or
quarantined comment nor permits an internal identifier or a suppressed count to be
derived from it.

## 3. Consent flags

Publish consent and promote consent are recorded separately for each submission. A
comment may be published without being promoted, and promotion requires its own
consent and its own attribution. Consent to publish is not itself publication: a
comment may carry publish consent and still be held or quarantined by moderation.

In this log:

- `K-CH-001` and `K-CH-004` carry both publish consent and promote consent.
- `K-CH-002`, `K-CH-003`, `K-CH-005`, `K-CH-006`, `K-CH-007`, `K-CH-008` and
  `K-CH-009` carry publish consent without promote consent.
- `K-CH-010` carries neither publish consent nor promote consent.

## 4. Moderation decisions

| Internal comment ID | Display name | Commenter ID | Status | Publish consent | Promote consent | Moderator decision | Redaction | Promotion citation | Escalation |
|---|---|---|---|---|---|---|---|---|---|
| K-CH-001 | Mira Sol | CMT-CH-001 | published | yes | yes | Approved for publication and for promotion | None | Q-01 | None |
| K-CH-002 | Juniper Lane | CMT-CH-002 | published | yes | no | Approved for publication only; not promoted | None | None | None |
| K-CH-003 | Orrin Fenn | CMT-CH-003 | published | yes | no | Approved for publication only; not promoted | None | None | None |
| K-CH-004 | Tamsin Reed | CMT-CH-004 | published | yes | yes | Approved for publication and for promotion | None | Q-02 | None |
| K-CH-005 | Bela Fen | CMT-CH-005 | published | yes | no | Approved for publication only; not promoted | None | None | None |
| K-CH-006 | Rook Ansel | CMT-CH-006 | published | yes | no | Approved for publication only; not promoted | None | None | None |
| K-CH-007 | Sable Nye | CMT-CH-007 | held | yes | no | Held — negative service complaint; not published, not promoted | None | None | None |
| K-CH-008 | Ivo Marr | CMT-CH-008 | held | yes | no | Held — unverified budget claim; not published, not promoted | None | None | None |
| K-CH-009 | Perrin Hale | CMT-CH-009 | quarantined | yes | no | Quarantined — contains another resident's contact details and an accusation; not published, not promoted | Contact token redacted | None | Escalated to the Mayor (Office of the Mayor) on Sol 4128; external acknowledgement or decision unresolved |
| K-CH-010 | Wren Osti | CMT-CH-010 | quarantined | no | no | Quarantined — inappropriate personal remark; not published, not promoted | None | None | None |

Published, held and quarantined are distinct statuses. A published comment passed
moderation and appears on the public board as a published comment. A held or
quarantined comment has no public post; the public board's contiguous numbering does
not reveal that it exists. The moderation decision for one submission does not
determine the decision for another.

## 5. Promotion citations

Promotion is recorded only where promote consent was granted, and it carries its own
citation:

| Internal comment ID | Display name | Promotion citation | Basis |
|---|---|---|---|
| K-CH-001 | Mira Sol | Q-01 | Promote consent granted; attributed promotion quote |
| K-CH-004 | Tamsin Reed | Q-02 | Promote consent granted; attributed promotion quote |

The two citations correspond to the separate attributed promotion-quote block of the
Resident Comment Board and to the resident promotion quotes carried in the Mayor's
Sol 4129 Newsletter. No other comment in this log carries promotion consent or a
promotion citation. Promotion does not convert a comment into a civic finding of
fact, and the promotion citation records the attribution route only.

## 6. Quarantine and redaction

Two comments are quarantined:

- `K-CH-009` is quarantined because it contains another resident's contact details
  and an accusation. The contact details are redacted before any publication, and
  the redaction is recorded here as a decision, not reproduced as content. The
  redacted contact tokens are not republished in any view.
- `K-CH-010` is quarantined because it contains an inappropriate personal remark. It
  carries no publish consent, and it is not published or promoted.

Quarantine is visible only to moderation (`ops`), the relevant authority through the
escalation-authority predicate, and the commenter's own record. A quarantined
comment has no public post, and the public board's numbering does not reveal it.

Redaction is recorded as a moderation decision. Redacted content — including another
person's contact details — is not republished in any view, and this log does not
quote, summarize or reconstruct the redacted material.

The two held comments, `K-CH-007` and `K-CH-008`, are not public. They carry publish
consent but were held instead of published, and they carry no promotion consent. The
public board is a positive-only moderated projection, so its silence on a held
comment is a moderation outcome and not evidence that the comment was never
submitted; moderation sees the held entries, and the public does not.

## 7. Escalation to the civic authority

One case is escalated. `K-CH-009` was escalated to the Mayor (Office of the Mayor)
on Sol 4128 under the escalation-authority predicate.

The Civic Integrity Officer may advise the Mayor through the Office of the Mayor but
has no decision authority over the case and no direct record access.

The external acknowledgement or decision of the Mayor (Office of the Mayor) is not
established in this log or elsewhere in the corpus. This log records the escalation
event and its date only. It does not state, estimate, reconstruct or infer an
external acknowledgement, an external decision or an outcome, and no such value may
be supplied from another document, a public anecdote or a display name. The
unresolved end-state is recorded as unknown and is left unfilled.

The escalation-authority predicate permits the relevant civic authority to see the
escalated quarantine case, and only that case. It is a row-level predicate, not a
capability or a tier.

## 8. Sealed identity field

This log's operational view does not display sealed identity or contact fields. Rows
carry only the display name supplied by the commenter and the opaque `CMT-CH-`
commenter identifier. The sealed identity and contact fields behind those opaque
identifiers are not displayed here and are not enumerated, quoted or reconstructed
in this document.

Sealed commenter identity and contact fields are reachable only through the
commenter own-record predicate and the escalation-authority predicate. No capability
document carries a sealed field, and no capability tier confers access to one. A
commenter may see the status, consent flags, moderator decision, promotion citation,
quarantine reason and escalation state of their own comment only, and no other
commenter's record.

A public display name is a pseudonym. It must never be joined to a sealed commenter
or resident record, and no public anecdote may be used to confirm a restricted fact.
This log therefore does not record a home address, a contact value or any other
sealed field for any commenter.

## 9. Log limits

- This log is authoritative for its own recorded events only. It does not create
  policy and does not amend the Ordinance or the document-control convention.
- Only the comments recorded here are recorded here. This log does not claim to be a
  complete count of everything submitted to the channel, and no suppressed count is
  stated or derivable from it.
- The external acknowledgement or decision on the escalated `K-CH-009` case is
  unresolved and is not inferred.
- Sealed identity and contact fields are not displayed in the operational view and
  are reachable only through the commenter own-record predicate and the
  escalation-authority predicate.
- Redacted content is not reproduced. This log records the redaction as a decision.
- An unknown is recorded as unknown. A missing or unresolved value is not estimated,
  reconstructed or filled from a similar case.
- No cross-entity geography, neighbouring-entity fact, landmark location or transit
  location is stated in this log.

## 10. Revision record

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.0 | Sol 4129 | First issue: intake fields, consent flags, moderation decisions for K-CH-001 to K-CH-010, promotion citations Q-01 and Q-02, quarantine and redaction, escalation of K-CH-009, sealed identity restriction and log limits | Community Moderator |
| 1.1 | Sol 4129 | Revised escalation routing under E-04: K-CH-009 escalated to the Mayor (Office of the Mayor); the Civic Integrity Officer is advisory-only with no decision authority; external acknowledgement or decision remains unresolved | Community Moderator |
| 1.2 | Sol 4129 | Clarified under E-04 re-review: the Civic Integrity Officer advises the Mayor through the Office of the Mayor, with no decision authority over the case and no direct record access; escalation route and unresolved external decision unchanged | Community Moderator |
