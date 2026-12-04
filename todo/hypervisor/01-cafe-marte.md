# TODO 01 — Cafe Marte Experiment

**Status:** complete — released and sealed (tag `cafe-marte-v1`)
**Owner:** Hypervisor (primary seat)
**Authority:** Human in the Loop (HITL)
**Scenario:** `scenarios/cafe-marte/`
**Prefix:** `CM-`
**Scope:** corpus only — no appliance lowering.

> Read-only to the Hypervisor. Status is updated by the Authority.

## Release record

- Corpus commit `2cca879`; seal commit `56e37a0`; tag `cafe-marte-v1`.
- Seal `7e971bf781adc65bcf3d00cc14e7c3bbcfd68639d5a9d666968f3c339f08f248`.
- HITL pack `reports/hypervisor/cafe-marte-hitl-pack.md`.
- Status: complete and released.

## Objective

Run the full supervised corpus experiment for Cafe Marte end to end, verify the
output against `docs/hypervisor-protocol.md` and the `(Query × Capability)` matrix,
and present a verified result to the HITL.

## Inputs

- `AGENTS.md`
- `docs/hypervisor-protocol.md`
- `docs/scenario-isolation.md`
- `rag-data-synthesizer/docs/corpus-generation-workflow.md`
- The Cafe Marte brief supplied by the Authority.

## Fixed decisions

- Capabilities: `public`, `staff`, `ops`, `hr`, `finance`; `hr` and `finance` disjoint.
- Authority: `canonical`, `derived`, `anecdotal`, `promotional`.
- Seed size: 10 relational documents.
- Determinism: scalar `f32` for corpus validation; `int8`/fixed-point is a later
  appliance concern, not part of this run.
- All content is invented by the model. No external grounding below the Hypervisor.

## Required wires

1. **Amendment** — one operations document amends another; staff sees the base,
   ops sees the amendment. View-local truth must differ and the hidden value must
   never leak.
2. **Ad-versus-ledger conflict** — a promotional claim conflicts with a canonical
   price and a finance figure. Only finance can resolve both halves.
3. **Missing-evidence pointer** — a working record cites an artifact that is not
   in the corpus; the correct behavior is abstention, possibly partial.

## Phases and gates

| Phase | Deliverable | Gate |
|---|---|---|
| 0. Interrogation | coordinator plan + blocking questions | G1 |
| 1. Resolution | Hypervisor decisions; material items to HITL | G1 |
| 2. Foundation docs | governance/IDs/access/conventions | G2 |
| 3. Core + dependents | procedures, amendment, records | G3 |
| 4. Independent review | domain, continuity, access, style lenses | G4 |
| 5. Approval + render | ledger, approval record, PDFs, index | G5, G6 |
| 6. HITL presentation | verified summary + matrix | — |

## Deliverables

- `BRIEF.md`, `corpus.yml`, `staff.yml`, `fact-ledger.yaml`
- 10 Markdown sources and rendered PDFs
- `documents/README.md` index
- `evaluation/MATRIX.md` — `(Query × Capability)` with expected behaviors:
  `A`, `AΦ`, `C`, `C*`, `P`, `X`, `∅`, `O`
- `reports/progress.md`, `content-review.md`, `content-approval.md`, `rendering.json`
- Hypervisor round log at `reports/hypervisor/cafe-marte.md`

## Verification checklist

- [ ] Every gate records evidence, not assurance.
- [ ] Ledger, source documents, and matrix agree.
- [ ] The three required wires exist and are traceable.
- [ ] Capability leakage is tested: HR and Finance cannot see each other.
- [ ] Staff answers use the base policy; ops answers use the amendment; neither leaks.
- [ ] Promotional and anecdotal claims are attributed, never asserted.
- [ ] Intentional unknowns remain unanswered and are listed.
- [ ] PDFs have extractable text, resolve links, and match report hashes.
- [ ] No writes outside `scenarios/cafe-marte/`; engine untouched.
- [ ] No self-approval; Coordinator did not write prose; Reviewers did not edit.

## HITL presentation

- One-page summary: scope, gates passed, open items.
- Matrix excerpt highlighting leakage and view-local cases.
- List of deliberate unknowns and conflicts.
- Evidence links (file paths, page references, hashes).
- Explicit go/no-go for TODO 02.

## Escalation

Material decisions go to the HITL: currency/calendar, notice policy, any change to
canonical truth, and any conflict that cannot be reconciled inside the corpus.
