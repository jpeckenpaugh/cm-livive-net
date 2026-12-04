---
document_id: CH-ADM-001
title: Civic Document Control, Precedence and Access Convention
document_type: governance_policy
department: Records and Registry
site_scope: city_hall
owner_role: City Clerk
author: Iona Vale
author_employee_id: EMP-CH-002
intended_audience: "Aurelia City Hall staff with staff access"
access_scope: staff
authority: canonical
status: current
version: "1.2"
issued_date: "Sol 4100"
approval_date: "Sol 4100"
approved_by: City Clerk
effective_date: "Sol 4102"
review_date: "Sol 4162"
relationships:
  - type: governs_access_for
    document_id: all_documents
    scope: Corpus identifiers, precedence, access labels, ownership predicates and comment lifecycle
---

# Civic Document Control, Precedence and Access Convention

| Control | Entry |
|---|---|
| Document ID | CH-ADM-001 |
| Owner | City Clerk, Records and Registry |
| Access scope | staff |
| Authority | canonical |
| Status | current |
| Version | 1.2 |
| Issued | Sol 4100 |
| Effective | Sol 4102 |
| Review | Sol 4162 |

## Fiction notice

Aurelia City Hall, its offices, roles, employee identifiers, departments, records,
documents and dates are fictional and were invented for this record set. They do not
describe a real institution, and no figure, name or date in this document should be
read as real-world guidance.

The access labels used here — `public`, `staff`, `ops`, `hr` and `finance` — are
test conventions for retrieval evaluation. They are not real security
controls, classifications or access-control guarantees, and nothing in this
document should be implemented as one.

## 1. Purpose and scope

This convention is the foundation document for City Hall document control. It fixes
how City Hall documents and records are identified, labelled, ranked and released so
that every later document applies the same vocabulary. It covers:

- document, ledger and query identifier families;
- lifecycle status labels;
- authority labels and the attribution rule;
- document precedence and amendment precedence;
- the five capability scopes and the visibility lattice;
- operational records and their relationship to policy;
- row-level ownership views and opaque identifiers;
- sealed own-record fields;
- the comment-box lifecycle and public numbering;
- unknowns, missing evidence and non-inference;
- approval, review and controlled-copy conventions.

This document states City Hall conventions only. Cross-entity geography — unit
position, adjacency, landmarks or transit — is outside its scope and is answered
solely from the shared geography registry `aurelia-commons-geo-v1`. No cross-entity
geographic claim is made or implied here.

This convention is administrative. It is subordinate to the Charter of the City of
Aurelia Commons and to the City's ordinances, and it sits below them in authority.
It governs document control only — identifiers, status labels, authority labels,
precedence application, access scopes and record conventions — and it cannot create,
amend, vary or repeal policy. It confers no authority on any office, record or
capability. Where this convention and a Charter provision or an ordinance differ on a
question of policy, the Charter or ordinance controls and this convention is read as
inconsistent on that point.

## 2. Document identifiers, status and revision labels

### 2.1 Identifier families

| Family | Form | Used for |
|---|---|---|
| Document | `CH-<AREA>-<NNN>` | One controlled document, for example `CH-ADM-001` |
| Ledger entry | `CHE-<NNN>` | One shared claim or decision in the scenario fact ledger |
| Query | `CH-Q<nn>` | One evaluation query, for example `CH-Q01` |

Identifiers are unique within the scenario and are never reused. A withdrawn,
superseded or cancelled identifier stays reserved and is not issued again for a
different document, claim or query. Identifiers are permanent: a revision keeps the
document identifier and changes only the version, dates and status. Areas are
administrative groupings only and do not themselves confer access.

### 2.2 Lifecycle status labels

| Status | Meaning |
|---|---|
| `current` | In force at the snapshot and authoritative within its rank and scope |
| `scheduled` | Approved but not yet in force; its effective date is in the future |
| `superseded` | Replaced in whole, or for a stated subject, and no longer authoritative for that scope |

Exactly one status applies to a document at a time. A document that is superseded
for one subject may remain `current` for every other subject it covers; the
superseded portion is identified by subject, not by deleting the document. A
controlled document is `current` at the snapshot unless it is recorded as
`scheduled` or `superseded`.

### 2.3 Revision and versioning

A revision that changes wording, a date, a scope or an authority label increments
the version and updates the revision record. Editorial corrections that do not
change meaning are recorded in the same revision record without creating a second
concurrent source. Only the current version is authoritative; earlier versions are
retained for history and are marked with the status that applied when they were
replaced.

## 3. Authority labels and attribution

Every document and every shared claim carries exactly one authority label.

| Authority | What it does | What it does not do |
|---|---|---|
| `canonical` | Settles a fact within its subject and its access scope | Does not settle subjects outside its own text |
| `derived` | Computes or summarizes from named canonical sources | Does not outrank, replace or correct those sources |
| `anecdotal` | Records an observation, working event or public quotation | Does not create policy or settle a canonical fact |
| `promotional` | Advertises an office, event or service | Does not assert a canonical fact, fee, day or entitlement |

Attribution rule:

- A `canonical` document is cited by its document identifier and issuing authority;
  it needs no further attribution to be relied on within its subject.
- A `derived` document must name the canonical sources it summarizes and must say
  that it is a summary. When a derived summary and a current canonical source
  disagree, the canonical source controls and the derived entry is treated as stale.
- An `anecdotal` quotation must be attributed to the source that recorded it and to
  the display name it quotes, if any. Attribution does not promote the quotation to
  canonical fact.
- A `promotional` claim or quotation must be attributed to the issuing office or
  named author and must be presented as promotional. It is never repeated as a
  settled fact, and it never overrides an ordinance, resolution or adopted schedule.

Authority and access are independent. A canonical document may be restricted to one
capability, and a public document may be merely promotional or anecdotal.

## 4. Document precedence and amendment precedence

Within the same subject, the frozen rank order is:

1. **Charter** — the highest civic authority.
2. **Ordinance** — controls within its subject matter.
3. **Resolution** — including an adopted schedule adopted by resolution.
4. **FAQ** — a derived summary only, not authoritative.
5. **Newsletter** — promotional only.

A higher rank controls over a lower rank where both speak to the same subject. A
lower rank speaks only where the higher ranks are silent, and only within its own
authority label. A derived FAQ or a promotional newsletter that conflicts with a
current ordinance, resolution or adopted schedule is stale or promotional on that
point and is resolved in favour of the higher rank.

The unranked public comment board is an anecdotal publication and carries no
governance rank.

Amendment precedence:

- A later resolution on the same subject supersedes an earlier resolution only for
  that subject. It does not repeal the earlier resolution as a whole.
- Every part of the earlier resolution outside the later resolution's stated subject
  remains `current`.
- An amendment is read together with its base document. Neither may be quoted in a
  way that hides the amended or unamended status of a specific line.

## 5. Capability scopes and visibility lattice

The five capabilities are fixed: `public`, `staff`, `ops`, `hr`, `finance`.

| Caller capability | May see |
|---|---|
| `public` | `public` documents only |
| `staff` | `public` + `staff` documents |
| `ops` | `public` + `staff` + `ops` documents |
| `hr` | `public` + `hr` documents |
| `finance` | `public` + `finance` documents |

Rules that follow from the lattice:

- A caller sees a document only when that document's access scope is inside the
  caller's tier. Anything outside the tier is refused, not summarized.
- `hr` and `finance` are mutually disjoint. Neither sees the other's documents.
- Neither `hr` nor `finance` sees the `staff` or `ops` tier.
- `ops` does not see `hr` or `finance` documents.
- Visibility is not authority. Seeing a promotional or anecdotal document does not
  make it canonical, and a canonical document outside the caller's tier stays
  unavailable to that caller.

This document is itself a `staff`-scope document, so it is visible to `staff` and
`ops` callers and is not visible to `public`, `hr` or `finance` callers.

## 6. Operational records and governance documents

A governance document — a charter, ordinance, resolution, adopted schedule, policy
or convention — is classified by this convention and placed in the document
precedence chain. This convention records and applies that precedence chain and the
document-control classification; it does not create, establish or vary substantive
policy.

An operational record — a working log or moderation log — is authoritative for its
own recorded events: the entries it actually contains, on the dates it records, with
the decisions it states. That authority does not extend beyond the record. An
operational record does not create policy, does not amend a governance document and
does not settle a rule.

Consequences:

- An operational record may record how a rule was applied in one case without
  changing the rule for other cases.
- An operational record may resolve an ambiguity in practice while the governing
  document remains the source of the rule.
- An operational record that is labelled anecdotal is still only anecdotal for
  anything beyond its own entries.
- A governance document and an operational record are never interchangeable
  citations for the same claim.

## 7. Row-level ownership views and opaque identifiers

The ownership view is **not** a sixth capability. It is a set of row-level
predicates applied inside an existing capability: a caller, an opaque principal, one
predicate, one requested row, and the fields that row may return.

- Every principal and every record is referenced by an opaque identifier. Names are
  not enumerated, and a view never lists another person's records.
- A predicate returns at most the requester's own row, and only the fields that
  predicate names.
- The three required own-record cases are:
  - **Commenter own record** — a commenter may see the status, consent flags,
    moderator decision, promotion citation, quarantine reason and escalation state
    of their own comment only, and no other commenter's record.
  - **Resident or service-applicant own record** (the patron-equivalent case) — a
    resident or applicant may see their own permit or service record only, and no
    other applicant's record.
  - **Personnel own record** — an employee may see their own personnel record only,
    and no other employee's record.
- A separate escalation-authority predicate permits the relevant civic authority to
  see an escalated quarantine case, and only that case.

No ownership predicate is a capability, a role or a tier. It cannot be combined with
another predicate, and it cannot be used to enumerate a table.

An own-record predicate is an orthogonal row-level access path, not a capability-tier
grant. It may return the principal's own row from an owning record even when that
document's access_scope is higher, but it never returns another row or an unlisted
field.

## 8. Sealed own-record fields

Some fields are sealed. A sealed field is reachable only through the own-record
predicate that names it, never through a capability document and never through a
capability tier.

- A sealed field in a personnel record is reachable only through the employee's
  own-record predicate. The `hr` capability sees personnel policy and non-sealed
  personnel fields; it does not see sealed personnel fields.
- Sealed commenter identity and contact fields are reachable only through the
  commenter own-record predicate and the escalation-authority predicate.
- No capability document carries a sealed field, and no document may quote one.
- A public display name is a pseudonym. It must never be joined to a sealed
  commenter or resident record, and no public anecdote may be used to confirm a
  restricted fact.

## 9. Comment-box lifecycle and public numbering

The comment channel has one owning record and one public projection.

**Public board.** The public board carries only published positive comments and a
separate block of promotion quotes with attribution. It carries no held or
quarantined comment, no internal identifier, no consent flag, no moderator note and
no sealed identity. Its publication is a moderated positive-only projection, so it
is evidence of what was published, not of everything that was submitted.

**Moderation and consent log.** The moderation and consent log is `ops`-only and is
the owning operational record for the lifecycle. For each internal comment it
records the per-comment status, publish consent, promote consent, moderator
decision, any redaction, any promotion citation and any escalation.

**Quarantine.** A quarantined comment is visible only to moderation (`ops`), the
relevant authority through the escalation predicate, and the commenter's own record.
It has no public post.

**Escalation.** Escalation to the civic authority is recorded in the moderation log.
An escalation may end at an unresolved external acknowledgement: this record shows
that the escalation was made and does not establish the external decision. The
unresolved end-state is recorded as unknown, never filled in.

**Public numbering.** Public post numbering is independent of internal intake order.
It is contiguous over published posts, so no gap reveals that a comment was held or
quarantined, and no reader can derive an internal identifier or a suppressed count
from the public sequence. Internal identifiers never become public post numbers.

**Redaction.** Redacted content, including another person's contact details, is not
republished in any view. Redaction is recorded in the moderation log as a decision,
not reproduced as content.

## 10. Unknowns, missing evidence and non-inference

This convention deliberately leaves some things unestablished. The rule is uniform:

- An unknown is recorded as unknown. It is not estimated, reconstructed, inferred
  from context or filled from a similar case.
- A missing artifact is cited by identifier only. For example, a cited inspection
  certificate recorded in an operational log but absent from the record is referenced
  by its identifier, and its result is not stated.
- An unresolved external acknowledgement or decision is recorded as an escalation
  event only; the decision itself is not invented.
- A public anecdote, display name or promotional claim never supplies a restricted
  fact, a sealed field or a missing result.
- A question outside the city's subject matter — including weather, another entity's
  internal facts or anything outside the settlement — is treated as out of domain or
  not established, not answered by invention.
- A partial answer is preferred to a complete-looking answer: state what the record
  supports and abstain on the rest.

## 11. Approval, review and controlled-copy conventions

- Dates are Sol-relative issue, approval, effective and review dates. No month or
  day calendar is implied.
- In-world approval is given by the accountable owner role named in the document's
  front matter. For this document the accountable owner is the City Clerk.
- Approval, effective and review dates are separate values: a document may be
  approved before it is effective, and its review date does not extend its force.
- The controlled copy is the current version held by Records and Registry. A copy
  that does not match the current version, status and dates is not authoritative.
- A superseded version is retained and marked `superseded`; it is consulted for
  history only.
- Approval of the fictional document is distinct from release approval. Release
  approval is a separate act and is not recorded in document front matter.

## 12. Questions and escalation

- Questions about identifiers, status, authority labels, precedence, access scope or
  the ownership predicates go to the City Clerk in Records and Registry.
- A conflict between two documents at the same rank is escalated rather than
  resolved by preference; it is recorded with both identifiers and the subject in
  dispute.
- A question that would require a sealed field, a restricted record or a missing
  artifact is answered with a refusal or a partial answer under section 10, not
  escalated as a request for the protected value.
- An escalated quarantine case is routed to the Mayor in the Office of the Mayor
  under the escalation predicate. The Civic Integrity Officer is advisory only, holds
  no decision authority in the case, and advises through the Office of the Mayor with
  no direct access to the record.
- A proposed change to a canonical value, an access scope, an authority label or the
  precedence order is a governance decision. It is escalated and, once decided, is
  recorded as a revision to this convention.

## 13. Revision record

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.0 | Sol 4100 | First issue: identifier families, status and authority labels, precedence, capability lattice, ownership predicates, sealed fields, comment lifecycle and unknown handling | City Clerk |
| 1.1 | Sol 4129 | Rank clarification: this convention is administrative, subordinate to the Charter and ordinance, governs document control only and cannot create or vary policy | City Clerk |
| 1.2 | Sol 4129 | Mayoral escalation routing for an escalated quarantine case, with the Civic Integrity Officer advisory only and holding no direct record access; §6 wording clarified so this convention records and applies the precedence chain without creating substantive policy | City Clerk |
