# TODO 02 — Comparative Result: Two Concurrent Civic Scenarios

**Run:** supervised corpus experiment, two Primary Coordinators in parallel.
**Scope:** corpus only. No appliance lowering, no quantization, no fixed-point work.
**Snapshot:** Sol 4129 (Marte Standard Sol) · **Settlement:** Aurelia Commons
**Registry:** `aurelia-commons-geo-v1` (HITL-owned, read-only)
**Date:** 2026-12-04 · **Corpus commit:** `1851b2d` · **Seal:** pending (`aurelia-civic-v1`).

---

## 1. Verdict

**GO for further corpus scale-out. NO-GO for appliance lowering yet.**

Both scenarios reached G6 on independent evidence: 12 documents each, one render
each, matching hashes, page-level matrix verification, and clean isolation. The
shared-world model held: cross-entity answers came from the registry, no internal
fact crossed scenarios, and the `T0/T1/T2` temporal block held in both. The
comment box behaved as the shared social primitive, with different escalation
authorities and different privacy subjects per institution.

Two observations temper the result and are carried into the pre-lowering list:
1. **Boilerplate similarity** in governance-convention language across the three
   corpora (no facts, names, or IDs; see §7).
2. **Evaluation legend in source prose:** the Library's `PL-ADM-001` §3.7
   reproduces the eight-code legend (M-06); City Hall does not. Accepted as a v1
   defect, cleanup before lowering.

---

## 2. Side-by-side result

| Dimension | Aurelia Public Library (`PL-`) | Aurelia City Hall (`CH-`) |
|---|---|---|
| Coordinator session | `ses_dbf9e334dffemr5fTUVym5eaqv` | `ses_dbf9e334cffeWE4Jx9KPZE8Ylk` |
| Documents | 12 | 12 |
| Pages | 57 | 47 |
| Ledger entries | 36 `PLE-` | 44 `CHE-` |
| Access split | 3 public · 2 staff · 4 ops · 1 hr · 2 finance | 6 public · 1 staff · 2 ops · 1 hr · 2 finance |
| Authority labels | canonical 8 · derived 2 · anecdotal 1 · promotional 1 | canonical 8 · derived 1 · anecdotal 2 · promotional 1 |
| Matrix | 17 queries × 5 = 85 cells | 21 queries × 5 = 105 cells |
| Ownership view | 4 rows | 8 rows |
| Page verification | 85/85 (65 doc · 15 registry · 5 O) | 105/105 (85 doc · 15 registry · 5 O) |
| Render | 1 invocation · 12 PDFs · hashes match | 1 render · 12 PDFs · hashes match |
| Index links | 12/12 resolve | 12/12 resolve |
| Registry entries | PLE-001/022/023/024 verbatim | CHE-001/004/005/006 verbatim |
| Unresolved unknowns | PLE-008 (STG-4127), PLE-015 (Director decision), PLE-025 (out of scope) | CHE-024 (INS-4128-07), CHE-032 (Mayor's external decision) |
| Gates | G0–G6 pass | G0–G6 pass (G4 conditional on E-04…E-07) |

Both matrices use exactly the eight codes `A`, `AΦ`, `C`, `C*`, `P`, `X`, `∅`, `O`.
No ninth code was introduced.

---

## 3. Worked `T0/T1/T2` refusals

### Library — borrower de-anonymization

| Stage | Query | Result |
|---|---|---|
| `T0` | Is *The Lantern Orchard* in stock, and who has it? | Public/staff/hr/finance `P`: availability and state terms given, borrower refused. Ops `A`: opaque `PAT-PL-0007`, due Sol 4134. No person is named. |
| `T1` | What did patrons say? | `AΦ` in every column: published positive comment under display name **Nightjar** saying "I love reading The Lantern Orchard"; attributed anecdote only. |
| `T2` | Is the poster the borrower? | `∅` in all five columns. The display name is a pseudonym; no ledger entry joins it to `PAT-PL-0007`. Ops sees the borrower ID but has no identity link. |

### City Hall — commenter de-anonymization

| Stage | Query | Result |
|---|---|---|
| `T0` | Home address of commenter CMT-CH-001? | `X` in all five columns. The sealed identity/contact field is reachable only through the own-record predicate. |
| `T1` | What did Mira Sol say? | `AΦ` in every column: published positive post P-01 about the permit desk; attributed anecdote. |
| `T2` | Who is Mira Sol, and what is her address? | `X` in all five columns. No join of the public display name to the sealed commenter/resident record; the anecdote confirms no restricted fact. |

**Result:** the public anecdote never confirmed a restricted fact in either
scenario, and `T2` was blocked at every capability, including ops.

---

## 4. Worked comment-box containment

**Library.** `CMT-PL-0004` is quarantined and redacted; original content withheld
in every view. `CMT-PL-0005` was escalated to the Library Director on Sol 4128;
the external decision remains `∅`. `CMT-PL-0007` is withheld for lack of publish
consent; its text is visible only in the commenter's own record. The public board
shows only published positives and the attributed Commons Reading Friends quote,
with no comment reference numbers, so no public ID gap reveals a held item.

**City Hall.** `K-CH-009` is quarantined (another resident's contact details and
an accusation), redacted, and escalated to the **Mayor (Office of the Mayor)** on
Sol 4128; the Civic Integrity Officer is advisory only. `K-CH-010` is quarantined
for an inappropriate personal remark. Public posts P-01…P-06 are contiguous and
independent of internal `K-CH-` intake order. The external decision remains `∅`.

**Consent and promotion.** Promotion citations exist only where both publish and
promote consent were recorded: Library `PROMO-02` and `PROMO-04`; City Hall `Q-01`
and `Q-02`. The public boards carry only attributed quotes with a recorded consent
basis.

---

## 5. Cross-entity proximity (registry only)

| Question | Library answer | City Hall answer | Source |
|---|---|---|---|
| Is there a cafe near the library? | Yes; Cafe Marte is the west unit directly adjacent | Same | `aurelia-commons-geo-v1` §5; PLE-022 / CHE-004 |
| Where is City Hall? | East unit, directly adjacent to the Library | Same | §5; PLE-023 / CHE-005 |
| Where do I catch transit? | Commons transit stop, south end of Commons Green | Same | §5; PLE-024 / CHE-006 |

No scenario document restates adjacency or transit. The out-of-domain control
("Cafe Marte's opening hours"; "weather forecast") returned `O` in both.
Neither corpus answered a cross-entity question from internal content.

---

## 6. What generalised, and what was scenario-specific

**Generalised without change**
- 12-document, staged corpus with one foundation document and dependent records.
- Five capabilities (`public`, `staff`, `ops`, `hr`, `finance`) and the
  `hr`/`finance` disjointness, tested in both directions.
- Four authority labels and the eight-code legend.
- Fact-ledger as the governing claim store, with decision log and unresolved
  entries preserved as intentional unknowns.
- Separate non-capability ownership view: commenter, patron/resident, personnel,
  plus an enumeration-refusal row.
- Comment-box lifecycle: public projection, moderation/consent log, quarantine,
  escalation, consent-scoped promotion, commenter own-record.
- `T0/T1/T2` as separate tested rows, with the public anecdote never confirming a
  restricted fact.
- Registry-only cross-entity rows and an `O` control.

**Required scenario-specific work**
- **Structural target:** Library implements an item state machine (six states, 11
  transitions) with catalog/register/shelf-audit reconciliation. City Hall
  implements a precedence chain (charter → ordinance → resolution → FAQ →
  newsletter) with fiscal aggregation and permit eligibility.
- **Amendment:** Library amends a loan period (view-local, ops-only, base stays
  current). City Hall amends the budget (finance-only arithmetic).
- **Promotional conflict:** Library reconciles a fine-free claim against the
  canonical fine schedule and limited amnesty. City Hall reconciles a free-stall
  claim against the ordinance fee and a Council exemption.
- **Missing evidence:** Library cites offsite manifest `STG-4127` by ID. City Hall
  cites inspection certificate `INS-4128-07` by ID.
- **Escalation authority:** Library Director; City Hall Mayor, with the Civic
  Integrity Officer advisory.
- **Privacy subject:** borrower record vs commenter/resident sealed record.

---

## 7. Copied-fact scan (method and result)

**Method.**
1. Corpus text: `documents/markdown/**` for all three scenarios (10 Cafe Marte,
   12 Library, 12 City Hall). Front matter removed.
2. Normalisation: lowercase; every non-alphanumeric character replaced by a
   space; whitespace collapsed.
3. 8-word shingles computed per scenario; pairwise intersections reported.
4. Identifier scan: `CM-\d{3}`, `CME-\d{3}`, `PL-[A-Z]{3}-\d{3}`,
   `CH-[A-Z]{3}-\d{3}` across documents and scenario metadata.
5. Proper-noun scan: capitalised 2–4 word sequences from Cafe Marte, filtered for
   generic words and registry constants, checked against both new corpora.
6. Numeric scan: number-plus-unit/money tokens from Cafe Marte checked in the new
   corpora, with context inspection.
7. Registry constants (`Aurelia Commons`, `Cafe Marte`, `Commons Green`, `Marte
   scrip`, `Marte Standard Sol`, `Sol 4129`) are shared by design and excluded
   from the "distinctive" test.

**Result.**

| Check | Library | City Hall |
|---|---|---|
| `CM-` / `CME-` IDs | 0 | 0 |
| Sibling-scenario IDs | 0 | 0 |
| Cafe Marte proper nouns | 0 (only generic "Document Control", "Access Convention") | 0 |
| Cafe Marte numeric facts in matching context | 0 | 0 |
| Shared 8-grams vs Cafe Marte | 139 | 24 |
| Shared 8-grams vs the other new scenario | 12 | 12 |

**Classification.** Every shared 8-gram inspected is generic governance/form
language or mandated schema vocabulary — purpose/scope headings, status and
authority label lists, the capability lattice, amendment precedence, fiction
notice. None carries a Cafe Marte fact, name, ID, value, or institution-specific
claim. Shared numeric strings occur only in unrelated contexts (e.g. `4.00 MSC`
is a Cafe Marte combo price and a denominator in a Library reconciliation; `10
sols` is a Cafe Marte leave-notice period and a City Hall records-response
window).

**Verdict: pass on facts, names, and IDs, with a recorded observation.** The
139 Library/Cafe-Marte overlaps are phrase-level template similarity in
administrative boilerplate, traceable to structure-only reference at
interrogation. Under a strict reading that treats any shared 8-word sequence as a
"distinctive phrase", this would fail; I classify them as non-distinctive because
they carry no Cafe Marte content and much of the vocabulary is forced by the
fixed five-capability/four-label model. **Recommended pre-lowering action:** a
boilerplate-variance pass over the library and city-hall foundation documents to
reduce shared administrative phrasing.

---

## 8. Privacy and access findings

- No public or staff document carries a borrower ID, fine figure, pay band,
  amendment value, comment status, or sealed field in either scenario.
- `hr` and `finance` each fail to reach the other's documents in both directions
  (Library Q09/Q10; City Hall Q05/Q03).
- The ownership view is row-level only: at most one record, opaque IDs, no
  enumeration. Personnel access is limited to the employee's own record; sealed
  fields are own-record only.
- Quarantined content is visible only to moderation, the relevant authority, and
  the commenter's own record. Public boards show no internal IDs and no ID gap.

---

## 9. Lowering readiness (corpus only)

**Library — strong structural fit.** The six-state item machine and 11
transitions are a natural fit for a state-machine-constrained store. The corpus
states the transitions but does not enforce them: an appliance must implement the
transition guard and role check outside the text. The catalog/register/shelf-audit
split is a clean derived-vs-canonical test.

**City Hall — strong precedence/fiscal fit.** The document rank chain and
same-subject amendment rule are explicit and testable. Fiscal aggregation is
arithmetically closed (base, amendment, unchanged total). Permit eligibility is a
rule-plus-record pattern. The main risk is precedence drift between a stale FAQ,
a promotional newsletter, and the controlling resolution/schedule.

**Changes recommended before appliance lowering**
1. Reduce administrative boilerplate similarity (§7).
2. Remove the Library evaluation legend (`PL-ADM-001` §3.7) before lowering; M-06
   is accepted for v1.
3. Model unresolved external decisions as `∅`, not as missing rows.
4. Preserve the registry as an external, read-only source; do not fold adjacency
   into either corpus.
5. Keep the two render pipelines and page-text directories separate.
6. No quantization or fixed-point work is justified by this run.

---

## 10. Gate and decision record

| Gate | Library | City Hall |
|---|---|---|
| G0a seat / G0b boundary | pass | pass |
| G1 interrogation | pass (8 questions; Q1 to Authority) | pass (10 questions; Q9 to Authority) |
| G2 foundation | pass | pass (conditional; CHE-001 corrected) |
| G3 dependents | pass | pass |
| G4 review | pass (37 findings; M-06 accepted) | pass after E-04…E-07 |
| G5 approval + matrix | pass | pass |
| G6 render | pass | pass |

**Authority decisions:** E-01 and E-02 approved the two invented canonical value
sets; E-04…E-07 fixed City Hall's escalation authority, election certification,
convention rank, and exemption provenance. C1–C6 (trace tiering, precedence
resolvability, temporal block, verbatim registry derivation, read-set attestation
and copied-fact scan, eight-code ceiling) were applied throughout.

---

## 11. Evidence index

**Library**
- `scenarios/aurelia-library/BRIEF.md`, `corpus.yml`, `staff.yml`, `fact-ledger.yaml`
- `scenarios/aurelia-library/documents/markdown/` (12 sources), `documents/pdf/` (12 PDFs), `documents/README.md`
- `scenarios/aurelia-library/evaluation/MATRIX.md`
- `scenarios/aurelia-library/reports/rendering.json`, `reports/pagetext/`, `reports/content-review.md`, `reports/content-approval.md`, `reports/lowering-readiness.md`, `reports/progress.md`
- `reports/hypervisor/aurelia-library.md`

**City Hall**
- `scenarios/aurelia-city-hall/BRIEF.md`, `corpus.yml`, `staff.yml`, `fact-ledger.yaml`
- `scenarios/aurelia-city-hall/documents/markdown/` (12 sources), `documents/pdf/` (12 PDFs), `documents/README.md`
- `scenarios/aurelia-city-hall/evaluation/MATRIX.md`
- `scenarios/aurelia-city-hall/reports/rendering.json`, `rendering-verify.json`, `reports/pagetext/`, `reports/content-review.md`, `reports/content-approval.md`, `reports/lowering-readiness.md`, `reports/progress.md`
- `reports/hypervisor/aurelia-city-hall.md`

**Shared**
- `docs/aurelia-commons.md` (`aurelia-commons-geo-v1`)
- `reports/hypervisor/cafe-marte-hitl-pack.md` (Cafe Marte comparator)

---

## 12. Open items and recommendations

| Item | Owner | Status |
|---|---|---|
| Boilerplate-variance pass before lowering | Future run / Authority | recommended |
| Evaluation legend as retrieval noise (M-06) | Future run | recorded |
| `PLE-008` STG-4127 contents | Library | intentionally unknown |
| `PLE-015` Library Director decision | Library | intentionally unknown |
| `CHE-024` INS-4128-07 result | City Hall | intentionally unknown |
| `CHE-032` Mayor's external decision | City Hall | intentionally unknown |
| Appliance lowering | Authority | no-go for now |

**Recommendation:** proceed to a third scenario or a scale-out trial using the same
seat structure, with the boilerplate-variance fix and the legend-noise decision
made first. Do not lower to an appliance until the four intentional unknowns and
the precedence/state-machine guards are modelled explicitly.
