---
document_id: CH-HR-001
title: Personnel Records and Own-Record Policy
document_type: hr_policy
department: People Operations
site_scope: city_hall
owner_role: People Operations Officer
author: Rhea Calder
author_employee_id: EMP-CH-005
intended_audience: "HR capability and employees using the own-record predicate"
access_scope: hr
authority: canonical
status: current
version: "1.0"
issued_date: "Sol 4115"
approval_date: "Sol 4115"
approved_by: People Operations Officer
effective_date: "Sol 4117"
review_date: "Sol 4175"
relationships:
  - type: governed_by
    document_id: CH-ADM-001
    scope: Own-record predicate and access conventions
  - type: governed_by
    document_id: CH-CHR-001
    scope: Civic employment authority
---

# Personnel Records and Own-Record Policy

| Control | Entry |
|---|---|
| Document ID | CH-HR-001 |
| Owner | People Operations Officer, People Operations |
| Access scope | hr |
| Authority | canonical |
| Status | current |
| Version | 1.0 |
| Issued | Sol 4115 |
| Effective | Sol 4117 |
| Review | Sol 4175 |

## Fiction notice

Aurelia City Hall, its offices, roles, employee identifiers, departments, records,
documents and dates are fictional and were invented for this corpus. They do not
describe a real institution, and no name, figure, range or date in this document
should be read as real-world operational, legal, clinical or financial guidance.

The access labels used across City Hall documents — `public`, `staff`, `ops`, `hr`
and `finance` — are corpus test conventions for retrieval evaluation. They are not
real security controls, classifications or access-control guarantees.

## 1. Purpose and scope

This policy establishes how personnel records are keyed, what paid leave accrues,
which pay-band labels apply, how a sealed accommodation note is protected, and how
the employee own-record predicate is applied. It applies to personnel records held
by People Operations at Aurelia City Hall.

This is an `hr`-scope, `canonical` policy. It is visible to the `hr` capability.
The `hr` capability sees this policy and non-sealed personnel fields; it does not
see sealed accommodation notes.

This document states personnel policy only. It makes no statement about the
position, adjacency, surroundings, landmarks or transport service of City Hall or
of any other place, and nothing in it should be read as such a statement.

## 2. Personnel record fields

Personnel records are keyed by an opaque employee identifier and a role code.
A personnel register may be maintained using those opaque identifiers and role
codes alone; an employee name is not required in the register.

The non-sealed fields covered by this policy are:

- the opaque employee identifier used to key the record;
- the role code identifying the role held;
- the applicable pay-band label under section 4;
- the paid-leave accrual balance maintained under section 3.

A record may also carry a sealed accommodation note. The sealed note is governed
by section 5 and is not a non-sealed personnel field.

Records are referenced by opaque identifier. A view or answer must not enumerate
another employee's record, and must not expose a name that the register does not
require.

## 3. Leave accrual

Paid leave accrues at **1.5 sols per 10-sol cycle**. Accrual is stated per 10-sol
cycle; no other accrual rate is established by this policy.

The accrued paid-leave balance is a non-sealed personnel field for the employee's
own record. It is not a sealed field.

## 4. Pay-band labels

Two pay-band labels apply to the roles covered by this policy:

| Pay-band label | Range |
|---|---|
| Civic Officer | 40-46 MSC per sol |
| Senior Officer | 48-56 MSC per sol |

The pay-band label and its range are non-sealed personnel fields. This policy
states the labels and their ranges; it does not establish any other band, rate or
entitlement.

## 5. Sealed own-record fields

A sealed accommodation note is visible only through the employee's own-record
predicate. It is not visible through any capability, including the `hr` capability.

- The `hr` capability sees personnel policy and non-sealed personnel fields; it does
  not see sealed accommodation notes.
- No capability document carries a sealed accommodation note, and no answer may
  quote one.
- A sealed note is not summarized, reconstructed or inferred from a non-sealed
  field, from another record, or from any other source.
- Where a sealed note is withheld, the withholding is recorded as a decision; the
  note's content is not reproduced.

## 6. Own-record access predicate

The own-record predicate is **row-level, not a sixth capability**. It is not a
capability, a role or a tier.

- A predicate names one opaque principal, one predicate, one requested row, and the
  fields that row may return.
- It returns at most the requester's own personnel record, and only the fields the
  predicate names.
- It cannot be combined with another predicate, and it cannot be used to enumerate a
  table or list other records.
- An employee may see only their own personnel record, including their own sealed
  accommodation note. **No employee may read another employee's record.**

The sealed accommodation note is reachable only through this predicate. The `hr`
capability does not reach it. The own-record predicate is an orthogonal row-level
access path; it does not make this hr-scope policy generally visible to a non-hr
caller, and it never returns another employee's record or an unlisted field.

## 7. Records retention and redaction

This policy does not establish a retention interval, a destruction schedule or a
disposal period for personnel records. Retention and record-lifecycle handling are a
records-governance matter and are not set by this document.

Redaction and withholding are recorded as decisions, not as reproduced content.
A sealed accommodation note is never republished in any view, and a redacted value
is not reconstructed from the surrounding record.

## 8. Confidentiality and escalation

- Questions about personnel-record fields, leave accrual, pay-band labels or the
  own-record predicate go to the People Operations Officer in People Operations.
- A request for a sealed accommodation note, or for another employee's record, is
  answered with a refusal under this policy; it is not treated as a request to
  estimate, infer or reconstruct the protected value.
- A question that would require a sealed field is answered with what the non-sealed
  record supports and an abstention on the rest.
- A proposed change to a canonical value, an access scope or an authority label is a
  governance decision. It is escalated and, once decided, recorded as a revision to
  this policy.

## 9. Revision record

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.0 | Sol 4115 | First issue: personnel record fields, paid-leave accrual, pay-band labels, sealed accommodation note, own-record predicate, retention/redaction and escalation | People Operations Officer |
