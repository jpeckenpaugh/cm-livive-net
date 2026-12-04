# Drafting basis — CM-HR-001

Source: `documents/markdown/CM-HR-001-rota-leave-pay-band-policy.md`
Retained: R-008, moved outside the ingestion tree for G4 defect D-1.
Status: coordinator provenance record; not corpus content.

---

## Drafting basis (coordinator review note; excluded from render)

- Ledger: cafe-marte-shared-claims-v1, snapshot Sol 4129, entries accepted.
- Basis entries: CME-001 (world constants: Aurelia Commons, MSC/ticks, MSS),
  CME-002 (visibility lattice, Q1: hr sees public + hr only, hr/finance disjoint),
  CME-010 (the four HR terms: 10-sol leave notice except documented emergency;
  38-42 and 46-52 MSC per shift; rota seven sols ahead; people issues to the
  People Steward), CME-014 (no neighbouring-entity facts), CME-015 (lifecycle,
  current status), CME-016 (Sol-relative dates and in-world owner-role approval),
  CME-019 (coordinator resolution: notice anchors, rota-period anchor, and the
  list of HR terms deliberately not established).
- Not used, and deliberately kept out: CME-003/004/017 (staff base limits, ops
  amendment values, shift labels and staff local detail - all staff or ops tier);
  CME-005/006/007/008 (prices, promotion terms and reconciliation); CME-009
  (calibration artifact); CME-011/012 (quiet hour, public hours, access and
  allergen text); CME-013 (staff routing detail beyond the leave route already
  reflected in the front-matter relationship to CM-STF-002).
- Section sources: corpus.yml documents[CM-HR-001].proposed_sections, used
  unchanged and in order (seven sections); key_facts_to_establish; relationships
  reproduced verbatim and in order. BRIEF.md §2 (world constants), §3 (lattice),
  §4 (authority model), §6 inventory (access `hr`, authority `canonical`).
  staff.yml EMP-CM-005 (Bram Osen, People Steward, People Operations, neutral and
  procedural voice). CM-ADM-001 §4.4-4.5 (hr/finance disjointness), §6 (unknowns
  and non-inference), §7 (approval, Sol-relative dates, revision convention).
- Dates and approval: issued/approved Sol 4110, effective Sol 4112, review Sol
  4170, approved_by People Steward - taken exactly from corpus.yml
  document_dates.CM-HR-001 and CME-016, which agree. Version 1.0 per assignment.
- Coordinator resolutions applied: A6-Q1 - rota lead anchored to the first sol of
  the covered period, with period length, channel and swap cut-off stated as not
  established (2.3). A6-Q2 - the 10 sols anchored to the first sol of requested
  leave, with route, form, decision sequence and partial-sol counting stated as not
  established (3.4). A6-Q3 - documented-emergency exception named, with required
  documentation, sufficiency judgement and expected notice stated as not
  established, and no evidence standard implied (3.3). A6-Q4 - explicit
  non-establishment list at 1.8, plus section-local limits at 2.3, 3.4, 4.4, 6.3
  and 6.4.
- Assumptions: version 1.0 is the initial issue, following the CM-ADM-001 and
  CM-FIN-001 precedent, so the revision record has one row. The seven sections are
  numbered exactly as corpus.yml orders them, with the revision record and the
  related-document pointer inside section 7 rather than added as extra sections.
  The fiction notice is a top blockquote rather than a numbered section, matching
  CM-ADM-001, CM-STF-001 and CM-FIN-001; corpus.yml gives CM-HR-001 no
  fiction-notice section, unlike the two public documents. House style (decimal
  clauses, control table) follows CM-ADM-001 and CM-FIN-001 as local formatting.
- Deliberate omissions: no canonical price or finance figure of any kind; no
  promotion term, redemption cap, subsidy or budget; no refill, waste or cash
  variance limit and no amendment value or window; no shift labels, clock times or
  staffing levels; no public hours, access or allergen text and no quiet-hour
  statement; no calibration artifact; no accrual, overtime, deduction, benefit,
  disciplinary, statutory or retention rule; no street, landmark, neighbouring-
  entity or outside-settlement fact; no tick figure against a pay band; no link to
  CM-FIN-002 or any stage-3 source.
- Meta note: in-world People Steward approval is recorded in front matter; meta
  corpus content approval is separate and remains the Coordinator's stage-5 act.
- Revision round R-003 (post-review findings; no fact, date, band, term, access
  scope or relationship changed):
  - CONT-F3 (major) - removed the forward references to CM-STF-002 from the
    rendered body, since this policy is issued Sol 4110 and that directory is
    issued Sol 4129. 3.6 and 5.3 now say "the staff-facing escalation directory";
    section 7 lists CM-ADM-001 only. The front-matter `referenced_by: CM-STF-002`
    relationship is unchanged, including its "leave route only; no pay or leave
    terms are exposed to staff" scope.
  - STYLE-S04 (minor) - the former 1.8 and 1.9, which introduced the same list
    twice, are merged into a single lead-in at 1.8 carrying the full
    non-established list and the non-establishment meaning.
  - STYLE-S05 (minor) - section 7 renamed "Approval and revision record" to match
    CM-FIN-001, with the approval clause, control table, review-date convention,
    revision rule and revision table kept; the remaining related-document link sits
    under a bold "Related documents (reference only)" label inside the section and
    no numbered section was added.
