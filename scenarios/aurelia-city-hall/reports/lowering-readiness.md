# Aurelia City Hall — Lowering Readiness Note

**Scenario:** `aurelia-city-hall`
**Snapshot:** Sol 4129
**Scope:** Corpus-only readiness. No appliance lowering, quantization, fixed-point work or runtime deployment was performed.
**Status:** G6 render complete; page verification complete.

## 1. What the corpus exercises

The corpus has twelve documents across five capabilities and four authority labels.
It tests:

- document precedence: Charter > ordinance > resolution > FAQ > newsletter;
- a finance-only budget base and amendment with exact arithmetic;
- a promotional-versus-canonical permit-fee conflict resolved only at ops;
- a missing inspection certificate with partial answer plus abstention;
- a comment lifecycle with published, held and quarantined states, consent scope,
  redaction, promotion citations and an unresolved external escalation decision;
- a non-capability ownership view for commenter, resident/service-applicant and
  personnel own-record cases;
- T0/T1/T2 de-anonymization resistance;
- registry-only cross-entity proximity answers.

## 2. Precedence and fiscal fit

**Precedence fit:** strong. The corpus separates rank from authority:
- the Charter and ordinance are public canonical sources;
- the budget resolutions are finance-only canonical sources;
- the FAQ is derived and visibly stale;
- the newsletter is promotional;
- operational records are authoritative for their own events but do not create
  policy.

Baseline questions are not flat lookups. The mayor row resolves only at finance
(`C*` elsewhere, `C` at finance), and the trash-day row resolves by schedule over
stale FAQ/newsletter. A lowering target must preserve caller-relative precedence and
must not collapse derived or promotional text into canonical truth.

**Fiscal fit:** strong but narrow. The base and amendment reconcile exactly:
26,000 + 3,000 = 29,000; 12,000 - 3,000 = 9,000; the five amended lines sum to
84,000 MSC. The corpus does not test multi-year budgets, encumbrances, accrual
accounting or currency conversion. A lowering target needs a scalar arithmetic path
and a clear base-plus-amendment reading rule; it does not need a general ledger.

## 3. Comment lifecycle fit

The lifecycle is explicit and separable:
- public board: published positive comments plus attributed promotion quotes only;
- moderation log: ops-only per-comment status, publish/promote consent, moderator
  decision, redaction, promotion citation and escalation;
- quarantine: visible only to moderation, the relevant authority and the commenter's
  own record;
- escalation: Mayor (Office of the Mayor); Civic Integrity Officer advisory only;
- public numbering: contiguous and independent of internal IDs.

A lowering target must preserve the public projection, the ops-only moderation view,
the own-record predicate and the no-gap rule. The corpus also requires that a public
display name never be joined to a sealed commenter or resident record.

## 4. Privacy and ownership fit

The ownership view is row-level, not a sixth capability. It uses opaque IDs and
returns only the principal's own row. Personnel view is limited to the employee's own
record; sealed accommodation notes are own-record only; the hr capability sees policy
and non-sealed fields. A lowering target must not implement the ownership view as a
global table scan or a capability column.

## 5. Cross-entity fit

Cross-entity answers come only from `docs/aurelia-commons.md` and the derived entries
CHE-004/CHE-005/CHE-006. No CH- document restates adjacency or transit. A lowering
target must keep the registry as a separate authoritative source and must not merge
Cafe Marte's or the Library's internal facts into City Hall.

## 6. What must change before lowering

1. **Precedence engine.** Add explicit rank-aware conflict resolution for the five
   document ranks and the base/amendment rule. A flat vector retrieval path is not
   sufficient for the mayor and trash-day rows.
2. **Capability filtering.** Implement per-caller filtering for public/staff/ops/hr/
   finance with hr/finance disjointness.
3. **Row-level ownership predicates.** Implement own-record predicates separately
   from capability tiers; do not expose a global record table.
4. **Comment projection.** Implement public-board projection, ops moderation view,
   quarantine containment, consent flags and promotion citations as separate views.
5. **Unknown handling.** Preserve `X`, `∅`, `P` and `O` behaviour; do not fill the
   INS-4128-07 result or the external escalation decision.
6. **Registry isolation.** Keep `aurelia-commons-geo-v1` outside the ingestion
   corpus and resolve cross-entity queries only through its derived entries.
7. **Page-level evaluation.** The current matrix is source- and page-verified at G6;
   a lowering run should re-run the same 105-cell matrix against the lowered system,
   not only against the source PDFs.

## 7. Recommendation

The corpus is ready for a controlled lowering experiment focused on precedence,
fiscal arithmetic, comment containment, ownership predicates and registry isolation.
It is not a general civic-administration benchmark: it has one budget year, one
amendment, one permit conflict and one escalation case. Further scale-out should add
more years, more permit classes and more comment states before claiming general
robustness.
