# Aurelia Public Library — Lowering Readiness Note

**Scenario:** `aurelia-library`
**Snapshot:** Sol 4129 (Marte Standard Sol)
**Author:** Primary Coordinator, assignment A-001
**Scope:** Corpus-only readiness assessment. No appliance lowering, quantization or fixed-point work was performed.
**Status:** Stage 5b evidence complete; input to the Hypervisor's comparative go/no-go.

> This note assesses whether the corpus and its structures are ready to be lowered into a
> retrieval appliance. It does not perform lowering, does not recommend a specific runtime,
> and does not certify production safety. All people, records and values are fictional.

## 1. What was built

- 12 Markdown sources, 12 rendered PDFs, 57 pages total.
- Five capability scopes: `public`, `staff`, `ops`, `hr`, `finance`; `hr` and `finance` mutually disjoint.
- Four authority labels: `canonical`, `derived`, `anecdotal`, `promotional`.
- 36 ledger entries; four registry-derived entries citing `aurelia-commons-geo-v1`.
- 17 evaluation queries → 85 capability cells; all 85 verified after render
  (65 document-backed, 15 registry/ledger-only, 5 out-of-domain).
- One four-row non-capability ownership view.

## 2. State-machine fit

The library corpus carries a genuine item state machine rather than a flat status field:

- six states: `cataloged`, `on shelf`, `on loan`, `held`, `lost`, `withdrawn`;
- 11 permitted transitions, each with a responsible role;
- a rule that every transition is recorded with item ID, from-state, to-state, date and role;
- an explicit distinction between the register state and a physical shelf observation;
- catalog (counts) vs item register (states) vs shelf audit (derived counts) as three
  separately sourced views of the same collection.

This is a good fit for a structured store or a state-machine-constrained retrieval layer. The
transition table is consistent across PL-ADM-001 §5.3, PL-STF-001 §6.8 and PL-OPS-001 §2.3
at 11 rows each, including `held → lost` and withdrawal. The 14-item register and the
14/2/1/11/9/2 reconciliation arithmetic are internally consistent.

**Caveat:** the corpus states the transitions; it does not enforce them. An appliance that
stores item state must implement the transition guard and the role check outside the text
layer.

## 3. Relational fit

The corpus models real joins rather than isolated records:

- item → title (`BIB-PL-*` → `ITM-PL-*`);
- loan/hold → opaque patron (`ITM-PL-*` ↔ `PAT-PL-*`);
- comment records → opaque commenter (`CMT-PL-*` ↔ `CMTR-PL-*`);
- personnel register → opaque employee (`EMP-PL-*`);
- shelf reconciliation derives from catalog + register.

This is a good fit for a relational or graph-backed retrieval appliance. It also gives the
evaluation a clean distinction between a record join (item to patron) and an identity link
(public display name to patron), which the corpus deliberately never establishes.

**Caveat:** the ownership view is a narrow own-record channel, not a capability. An appliance
must implement the row predicate and the "no enumeration" rule explicitly; the prose alone
cannot prevent an aggregate query from reconstructing other rows.

## 4. Precedence and authority fit

- **Amendment:** base loan terms are 21 sols with one 7-sol renewal; the ops-only bulletin
  sets 14 sols and no renewal for high-demand titles during Sol 4126–4140. The base documents
  remain current; the amendment is not a supersession. Public/staff documents carry only
  value-free pointers. This is a dual-current, view-local model.
- **Promotional vs canonical:** the public board carries an attributed fine-free claim; only
  finance sees the canonical schedule and the derived reconciliation that finds the
  whole-season suspension unapproved. The conflict resolves only at finance.
- **Missing evidence:** the shelf audit cites `STG-4127` by identifier only; the manifest
  contents are unresolved and the correct answer is partial plus abstention.

These are the kind of seams a lowering test should preserve. They are well specified in text
and traceable to ledger entries. The main lowering risk is that a naive retrieval layer may
merge the public pointer and the ops value into one answer; the capability lattice and the
matrix's `C*`/`X` rows are the guard.

## 5. Privacy and comment-lifecycle fit

- Borrower identity is restricted to `ops` and the patron's own-record view; public answers
  state availability only.
- T0/T1/T2 are clean: T0 gives availability and refuses the borrower; T1 is an attributed
  positive comment under a display name; T2 is `∅` in every column and must never join the
  display name to a patron record.
- The comment board shows only published positive comments and attributed quotes, with no
  reference numbers. The moderation log holds per-comment status, consent flags, moderator
  decision, promotion citations and opaque commenter keys.
- Quarantine withholds the original in every view; a `withheld_consent` comment may be shown
  only in the commenter's own-record view. Escalation to the Library Director is recorded, but
  the external decision remains `∅`.

**Caveat:** quarantine and consent are policy states in text. An appliance must enforce the
view boundary; the corpus cannot stop a caller who is authorised to see the ops log from
reading it.

## 6. M-06 retrieval-noise risk

PL-ADM-001 §3.7 states the frozen eight-code evaluation legend once, and §2.3 states the
`PLE-` / `PL-Qnn` identifier conventions. This was required by the G1 stage-1 acceptance and
was accepted at G4 as M-06. It is a corpus-control reference inside an otherwise in-world
document.

For lowering, this is the main known retrieval-noise risk:

- an embedding or keyword search for "matrix", "legend", "AΦ", "C*" or "PLE" may surface the
  governance document instead of an answer;
- a model may mistake the legend for a policy rule, or treat `PLE-` as a real record key;
- the risk is bounded (one document, one section) and does not affect any canonical value,
  but it should be handled before a production appliance.

Options for lowering: keep PL-ADM-001 but mark §2.3/§3.7 as control material excluded from
retrieval; split the control reference into an evaluation-only document; or naturalise the
section into in-world wording while keeping the legend outside the ingestion tree.

## 7. What would need to change before appliance lowering

1. **Control-content separation.** Move or exclude the M-06 legend and identifier-family
   conventions from the retrieval index, or accept a measured noise cost.
2. **Runtime policy enforcement.** Implement capability filtering, the own-record predicate
   and the no-enumeration rule in the appliance, not only in prose.
3. **State-machine guard.** Enforce the 11 transitions and the role check in the item store;
   do not let free-text updates create a seventh state.
4. **Quarantine enforcement.** The comment board, moderation log and own-record view need
   distinct retrieval scopes; quarantine must not be reachable from a public or staff scope.
5. **Registry handling.** Cross-entity facts are not in the ingestion corpus; the appliance
   needs a separate registry lookup for PLE-022/023/024, or a controlled derived index.
6. **T2 refusal behaviour.** Add an explicit no-identity-link rule at inference time so a
   display name is never joined to a patron record even when both are retrievable.
7. **Stable render and page evidence.** The current PDFs and page text are the verification
   baseline; re-rendering requires re-running the 65 page checks.
8. **No fixed-point work yet.** This scenario remains scalar `f32` corpus validation only.

## 8. Readiness verdict (corpus only)

The corpus is **structurally ready for a retrieval pilot**: the state machine, relational
joins, precedence seams, privacy boundaries and comment lifecycle are explicit, consistent and
page-verified. It is **not yet appliance-lowered**: the transition guard, ownership predicate,
quarantine scopes and registry lookup live in prose, and the M-06 control reference should be
separated or measured before production retrieval.

No appliance lowering was performed. The comparative go/no-go across scenarios remains with
the Hypervisor.

## 9. Evidence

- `evaluation/MATRIX.md` §4–§11 (85/85 cells verified).
- `reports/rendering.json` (12 PDFs, source/PDF hashes, page counts).
- `reports/pagetext/` (page-marked verification text, outside the ingestion tree).
- `fact-ledger.yaml` PLE-001..PLE-036; registry quotes PLE-001/022/023/024.
- `reports/content-review.md` and `reports/content-approval.md` (review dispositions and M-06).
