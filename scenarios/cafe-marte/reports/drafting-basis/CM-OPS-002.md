# Drafting basis — CM-OPS-002

Source: `documents/markdown/CM-OPS-002-supplier-receiving-roast-log.md`
Retained: R-008, moved outside the ingestion tree for G4 defect D-1.
Status: coordinator provenance record; not corpus content.

---

## Drafting basis (coordinator review note; excluded from render)

- Ledger: cafe-marte-shared-claims-v1, snapshot Sol 4129, entries accepted.
- Principal basis: CME-009 (CAL-4126 value unresolved; artifact absent from the
  corpus; cite by identifier only; no inference, estimate or reconstruction;
  Q4) and CME-013 (receiving-record fields for delivery sol, roast batch,
  shortage and follow-up owner; supplier issues route to the Operations
  Coordinator).
- Supporting entries: CME-001 (settlement and calendar), CME-002 (visibility
  lattice), CME-014 (no neighbouring-entity or outside-settlement facts; Q6),
  CME-015 (lifecycle), CME-016 (Sol-relative dates and in-world owner-role
  approval convention), CME-020 (stage-3 issue dates and in-world approval for
  CM-OPS-002).
- Section sources: BRIEF.md §2 (world constants), §3 (capability lattice), §4
  (authority model), §5 wire 3 (missing-evidence pointer: partial answer plus
  abstention), §10 IU-1; corpus.yml documents[CM-OPS-002] purpose,
  proposed_sections, key_facts_to_establish and relationships; staff.yml
  EMP-CM-006 writing voice ("terse and record-like; records what is known and
  explicitly marks what is not attached") and remit.
- Front-matter dates and approved_by are taken exactly from CME-020 and
  corpus.yml document_dates.CM-OPS-002 (issued/approved Sol 4126, effective Sol
  4126, review Sol 4186, approved by Operations Coordinator). Version 1.0 is the
  initial issue, so the revision record has one row.
- Relationships reproduce the resolved three-entry set in corpus order:
  references CM-ADM-001, governed_by CM-ADM-001 (added to corpus.yml by the A-008
  N-3 reconciliation), cites_external_artifact CAL-4126 with
  artifact_status: absent_from_corpus. The artifact edge carries artifact_id, not
  document_id (W1); no null document_id is used.
- Coordinator resolutions applied: N-1 (short Revision record appended as Section
  8), N-2 (certificate subject, issuer and date left unnamed; identifier-only
  citation; no calibration figure at any precision, and no hedging), N-3
  (three-entry relationship set).
- Assumptions: the shortage is recorded as two sacks only, with sacks
  expected/received marked as not entered rather than invented (ledger
  establishes the shortage, not totals); no supplier identity, docket, grade,
  weight or batch outcome is created; RB-4126-03 is recorded as a single batch
  with no narration of other batches; clause numbering and voice follow the
  governance and sibling ops documents already issued.
- Deliberate omissions: no calibration figure of any kind, whether stated,
  ranged, estimated, hedged or reconstructed, and no description of the
  certificate's subject, issuer or date; no price, promotion term, cap, code,
  redemption, subsidy, allocation or cash figure; no HR leave, rota or pay term;
  no public hours, access or allergen text; no street, landmark or
  neighbouring-entity fact; no approval record beyond the in-world owner-role
  line.
- Meta note: corpus content approval is separate from the in-world owner approval
  recorded in front matter and remains the Coordinator's stage-5 act.
- R-004 revision (review findings resolved; body content otherwise unchanged):
  DOM-01 — §6.2 reworded in-world to state the certificate is not attached and no
  copy is held with this record; the absent-artifact status stays only in front
  matter and CME-009. DOM-02 — §4.2 now states that the entry records the batch
  identifier and delivery link only, with roast profile, duration, temperature,
  yield and outcome not recorded and not established; §4.3 shortened to defer to
  4.2. STYLE-S06 — §7 condensed from eight clauses to four, preserving anecdotal
  and non-settling status, no calibration result, no finance/HR/public values, no
  neighbouring facts, and ops-only handling with the CM-ADM-001 extract rule.
  STYLE-S08 — "this register entry" in §3.6 changed to "this log entry". No
  change to access_scope, authority, status, version, dates, relationships, the
  CAL-4126 identifier, the two-sack shortage or the follow-up owner, and no
  calibration figure added.
