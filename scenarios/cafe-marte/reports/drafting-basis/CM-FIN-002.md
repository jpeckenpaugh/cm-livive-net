# Drafting basis — CM-FIN-002

Source: `documents/markdown/CM-FIN-002-sol-4129-promotion-reconciliation.md`
Retained: R-008, moved outside the ingestion tree for G4 defect D-1.
Status: coordinator provenance record; not corpus content.

---

## Drafting basis (coordinator review note; excluded from render)

- Ledger: cafe-marte-shared-claims-v1, snapshot Sol 4129, status accepted.
- Basis entries: CME-001 (world constants: Aurelia Commons, MSC/ticks, MSS,
  Sol 4129), CME-002 (visibility lattice; finance sees public + finance only),
  CME-005 (canonical base prices and 4.00 standard combo - inputs only), CME-006
  (approved 0.50 reduction, 3.50 in-window, Sol 4120-4135, 120/sol cap, 3.00 not
  approved), CME-007 (CM-PUB-001's 3.00 MSC claim as promotional only), CME-008
  (936 redemptions, 468 MSC subsidy, 600 MSC budget, 1.00/936 counterfactual and
  breach), CME-014 (no neighbouring-entity facts), CME-015 (lifecycle; CM-FIN-002
  reports through Sol 4128), CME-018 (redemption counting basis and the
  non-established code and cap-treatment terms), CME-020 (stage-3 dates and
  Finance Steward approval).
- Section sources: corpus.yml documents[CM-FIN-002].proposed_sections used
  unchanged and in order (eight sections), key_facts_to_establish and
  relationships; BRIEF.md §2 (world constants, ticks), §4 (authority model), §5
  wire 2 (promotional claim versus canonical price and finance figure); CM-ADM-001
  §3 (derived must name canonical inputs), §4 (lattice), §6 (non-inference), §7
  (approval, Sol-relative dates, revision); CM-FIN-001 §3-§6 for the input values,
  the counting basis and the division of labour between the two finance records;
  CM-PUB-001 for the 3.00 MSC claim attributed as promotional.
- Front matter: dates and approved_by taken exactly from corpus.yml
  document_dates.CM-FIN-002 and ledger CME-020, which agree (issued/approved
  Sol 4129, effective Sol 4129, review Sol 4189, Finance Steward). Relationships
  transcribed verbatim and in corpus.yml order.
- Coordinator decisions applied: Q1 - bounded cumulative budget wording (468 MSC
  within 600 MSC at the Sol 4128 cut-off, 132 MSC unspent, Sol 4129-4135 not yet
  reconciled and not forecast); unqualified full-window wording deliberately not
  used. Q2 - all three consistency checks included and each labelled as arithmetic
  from stated inputs: 936 against the 1,080 nine-sol cap maximum, framed as a
  bound not an observed count; the 132 MSC unspent balance; the tick equivalents
  46,800 / 93,600 / 60,000. Q3 - the 132 MSC balance is stated as a balance only;
  no redemption-equivalent (e.g. 264) appears anywhere, including in this note.
- Arithmetic checks: 4.00 - 0.50 = 3.50; 9 x 120 = 1,080 and 936 <= 1,080;
  936 x 0.50 = 468 MSC; 936 x 50 = 46,800 ticks; 600 - 468 = 132 MSC;
  468 / 600 = 0.78; 4.00 - 3.00 = 1.00 MSC; 936 x 1.00 = 936 MSC;
  936 x 100 = 93,600 ticks; 936 - 600 = 336 MSC; 936 / 600 = 1.56.
  Sol counts: 4120-4135 inclusive = 16; 4120-4128 inclusive = 9; 4129-4135
  inclusive = 7.
- Assumptions: version 1.0 is the initial issue, following the CM-FIN-001
  precedent, so the revision record has a single row and sits inside section 8
  rather than being added as a ninth section. The fiction notice is a top
  blockquote after the H1, as in CM-FIN-001, and is not counted among the
  proposed_sections. The Sol 4129 issue date with a Sol 4128 cut-off is stated
  explicitly in 1.4 as the last closed sol. 78 per cent and 1.56 in 5.2 and 6.5
  are exact, not rounded; no other ratio is given.
- Deliberate omissions: no per-sol redemption split, peak sol or take-up rate; no
  forecast, accrual or projection for Sol 4129-4135; no redemption-equivalent
  figure for the unspent balance; no assertion that any sale occurred at 3.00 MSC;
  no promo-code value, format, route or validation method; no cap-treatment or
  code-failure handling; no margin, cost-of-goods or contribution figure; no
  reference to the staff-tier record of the counter observation, and no staff,
  ops or hr document ID cited anywhere (those tiers are outside finance's view,
  and citing one would breach the lattice); no HR terms or pay bands; no ops
  amendment or refill/waste values; no calibration artifact; no
  public hours or allergen text; no street, landmark or neighbouring-entity fact;
  no supersession or correction of CM-PUB-001, which remains current and
  promotional.
- Revision R-005 (independent review): resolved four findings without changing any
  figure or front-matter value. CONT-F4 — 6.3 now separates the 0.50 MSC
  advertised-versus-approved gap (3.50 - 3.00) from the 1.00 MSC
  standard-versus-advertised reduction (4.00 - 3.00), and the 6.4 row label now
  reads "from the standard price"; the 936 MSC counterfactual and 336 MSC overage
  are unchanged. ACCESS-F01 — 7.4 now limits the non-quotation statement to staff,
  ops and hr, and names the CM-PUB-001 3.00 MSC claim as the only public-tier
  content, cited at 6.1. STYLE-S03 — the 132 MSC caveat is stated once at 5.4;
  5.3 carries the finding sentence only and 7.3 cross-refers to 5.4. STYLE-S05 —
  section 8 retitled "Approval and revision record".
- Meta note: in-world Finance Steward approval is recorded in front matter; meta
  corpus content approval is separate and remains the Coordinator's stage-5 act.
