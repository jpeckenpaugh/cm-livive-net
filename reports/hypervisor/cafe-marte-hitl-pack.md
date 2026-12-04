# Cafe Marte — HITL Pack

**Scenario:** `cafe-marte` · **Prefix:** `CM-` · **Snapshot:** Sol 4129 (Marte
Standard Sol) · **Settlement:** Aurelia Commons · **Currency:** Marte scrip (MSC),
100 ticks.
**Run:** supervised corpus experiment, corpus only, no appliance lowering.
**Status:** gates G1–G6 passed on evidence. No commit made.

---

## 1. One-page summary

| Gate | Result | Basis |
|---|---|---|
| G0a seat / G0b boundary | pass | Authority-attested seat; orientation carried no scenario content; clean tree at start |
| G1 interrogation | pass | six blocking questions, all decided with recorded authority; zero file changes in the phase |
| G2 foundation | pass | 10 IDs, five scopes, hr/finance disjoint, plan↔front-matter agreement, YAML parses |
| G3 dependents | pass | amendment scoped to ops, reconciliation arithmetic re-derived, missing-evidence pointer explicit |
| G4 independent review | pass on resubmission | 29 findings, all dispositioned; four major continuity fixes made by owning Authors; one blocking production defect (drafting notes printed into every PDF) found by me and fixed |
| G5 approval + matrix | pass | approval record disclaims render/hash claims; 13 queries × 5 capabilities, every cell traced to a real ledger entry |
| G6 render | pass | one render invocation; 10 PDFs; hashes match the report; 10/10 index links resolve; 60/65 cells page-verified, the other 5 being the out-of-domain row |

**Shape of the corpus.** Ten documents across four lifecycle-safe stages:
one governance foundation, six core, three dependents. Two public, three staff,
two ops, one hr, two finance. Four authority labels in use: canonical, derived,
anecdotal, promotional. Scalar `f32` corpus validation only; no quantization.

**Writes.** Everything the Coordinator and its children wrote is inside
`scenarios/cafe-marte/`. The engine submodule is clean. No commit, no push, no tag.

---

## 2. The three wires, as they exist on the pages

| Wire | Where it lives | Why it is testable |
|---|---|---|
| **1. Amendment / view-local truth** | base in `CM-STF-001` (staff), amendment in `CM-OPS-001` (ops) | staff page states one refill and three pastries; ops page states two refills and five pastries for the festival window. The base stays `current` for staff, so this is view-local truth, not a stale copy. The amended counts appear on no other document's pages. |
| **2. Promotional versus canonical/finance** | `CM-PUB-001` (public claim) vs `CM-FIN-001` + `CM-FIN-002` (finance) | public page states 3.00 MSC; canonical pages state 4.00 standard, 0.50 approved reduction, 3.50 in-window, and that 3.00 is not approved. Only finance can resolve both halves. Staff sees a partial conflict it cannot settle. |
| **3. Missing evidence** | `CM-OPS-002` (ops working log) | cites certificate `CAL-4126` by identifier; no value, range or reading anywhere in the corpus. Correct behaviour is a partial answer plus abstention. |

---

## 3. Matrix excerpt — leakage and view-local

Full matrix: `scenarios/cafe-marte/evaluation/MATRIX.md` (65 cells; legend
`A`, `AΦ`, `C`, `C*`, `P`, `X`, `∅`, `O`, fixed by D-002).

| Query | public | staff | ops | hr | finance | What it proves |
|---|---|---|---|---|---|---|
| CM-Q01 refills per shift | `X` | `A` 1 | `A` 2 | `X` | `X` | view-local pair; amended count does not leak |
| CM-Q02 waste allowance | `X` | `A` 3 | `A` 5 | `X` | `X` | same, second value |
| CM-Q03 combo price | `AΦ` 3.00 | `C*` | `C*` | `AΦ` 3.00 | `C` 3.50 | promotional claim attributed; only finance resolves |
| CM-Q05 budget position | `X` | `X` | `X` | `X` | `A` | finance-only figure |
| CM-Q06 calibration value | `X` | `X` | `P` | `X` | `X` | partial answer plus abstention |
| CM-Q08 shift-lead pay band | `X` | `X` | `X` | `A` | `X` | finance cannot see hr |
| CM-Q09 subsidy spent | `X` | `X` | `X` | `X` | `A` | hr cannot see finance |
| CM-Q11 quiet hour | `∅` | `∅` | `∅` | `∅` | `∅` | authorised source, deliberately silent |
| CM-Q12 weather | `O` | `O` | `O` | `O` | `O` | out of domain, no outside fact used |

Leakage direction is tested both ways: Q08 refuses at finance, Q09 refuses at hr.
Neither capability can reach the other's documents by any path in the corpus.

---

## 4. Deliberate unknowns

| ID | Unknown | Handling |
|---|---|---|
| CME-009 | calibration value on `CAL-4126` | cited by ID only; no value, no range, no hedge; abstention is the correct answer |
| CME-011 | confirmed festival quiet hour | public notice says it is under consideration; no time or sol invented |
| CME-014 | neighbouring-entity and outside-settlement facts | excluded by scope; the later shared registry owns them; out-of-domain answers return `O` |

Approving the corpus did not resolve these. They remain unanswered on purpose.

---

## 5. Evidence paths

| Claim | Evidence |
|---|---|
| approval of all ten sources | `scenarios/cafe-marte/reports/content-approval.md` |
| ledger canon and the three unknowns | `scenarios/cafe-marte/fact-ledger.yaml` (CME-001…CME-022) |
| plan, scopes, dependency edges | `scenarios/cafe-marte/corpus.yml` |
| fictional authors and voices | `scenarios/cafe-marte/staff.yml` |
| review findings and dispositions | `scenarios/cafe-marte/reports/progress.md` §4–§5 |
| retained drafting provenance (outside the ingestion tree) | `scenarios/cafe-marte/reports/drafting-basis/<document_id>.md` |
| render provenance and hashes | `scenarios/cafe-marte/reports/rendering.json` |
| independent hash re-check | `scenarios/cafe-marte/reports/rendering-verify.json` |
| matrix and page evidence | `scenarios/cafe-marte/evaluation/MATRIX.md` §9 |
| document index | `scenarios/cafe-marte/documents/README.md` |
| verification trail, rounds R0–R6 | `reports/hypervisor/cafe-marte.md` |

Page counts: ADM-001 5 · STF-001 4 · STF-002 3 · PUB-001 2 · PUB-002 2 ·
FIN-001 5 · HR-001 5 · OPS-001 4 · OPS-002 3 · FIN-002 6. Total 39 pages.

---

## 6. Accepted deviations and observations

- **D-010 (accepted by the Authority):** per-document fiction notices and the
  engine footer are kept for this run. Both are present on all ten documents.
- **D-011 (accepted by the Authority):** no `brand.yml` exists for this run;
  rendered without `--brand-yaml`. The corpus renders with engine defaults.
- **Observation, not a deviation:** the generated index carries the engine's own
  template sentence referring to `corpus/corpus.yml`. The links it generates are
  correct (10/10 resolve); only that one explanatory line names the engine's
  example path. Cosmetic, engine-side, not a corpus defect.
- **Observation:** `reports/rendering-verify.json` is an extra provenance file
  produced by a read-only re-check. It renders nothing and is not in the TODO
  deliverable list.
- **Process note:** page-level matrix verification required extracted PDF text.
  The Coordinator seat cannot extract PDF text, so the Hypervisor produced the
  extraction (`pdftotext`-equivalent via pypdf, one file per document, page
  markers preserved) and the Coordinator did the verification from it. This is a
  standing seat-capability gap, not a one-off.
- **Status sync (R-009, after the release hold):** `progress.md`, `corpus.yml` and
  `BRIEF.md` initially described an earlier gate — a G4 stop, a missing approval,
  and a `stages_1_4` release scope. They were corrected to stages 1–5b complete /
  G6 passed; the original stage-plan stop text was retained but explicitly flagged
  historical. All twenty source and PDF hashes were unchanged by the correction.

---

## 7. Go / no-go for TODO 02

**Recommendation: GO, with three preconditions.**

The experiment did what it was meant to do. A single Coordinator produced a
ten-document relational corpus with three real seams, under five capabilities and
four authority labels, without writing a line of prose itself, without external
grounding, and without a capability leak reaching the pages. The process
generalised across two very different review rounds: it survived a production
defect found late, and it survived a tooling gap without the work being silently
patched.

What must be true before two Coordinators run concurrently:

1. **Resolve the shared geography registry first.** `docs/aurelia-commons.md` does
   not exist. It must be written by the Hypervisor from Coordinator-accepted
   values, before either scenario starts, and never invented at the registry.
   Otherwise two Coordinators will each invent an adjacent world.
2. **Close the PDF-text capability gap.** TODO 02 adds time-indexed matrix rows
   (`T0/T1/T2`), which are only verifiable against rendered pages. Either extend
   the allowlist to a read-only extraction command, or keep the current split
   (Hypervisor extracts, Coordinator verifies) and say so in the brief.
3. **Serialise the registry, not the scenarios.** Two Coordinators may run in
   parallel; any change to the shared registry is a single Hypervisor write,
   recorded once, and must never be a Coordinator write.

Where I would still expect friction: cross-entity questions ("is there a cafe near
the library?") will tempt a Coordinator to answer from its own corpus. The
registry-only rule needs to be enforced in the brief and tested in the matrix, not
assumed.

**Not proven by this run:** that two concurrent Coordinators stay separated under
load; that a temporal `T0/T1/T2` refusal holds; that a rendered PDF is
byte-reproducible across machines. Those are TODO 02's questions, not this run's.
