# Supervised Corpus Synthesis

An experiment in **top-down multi-agent corpus generation**. A single Hypervisor
supervises a Primary Coordinator, which instantiates bounded Authors and
independent Reviewers to build fictional document corpora for RAG testing.

The first scenario is **Cafe Marte** — a fictional cafe on Mars. It is deliberately
non-Earth (fictional settlement, fake currency, invented organisations) so that
pretrained models cannot answer from memory and every answer must come from the
corpus.

This repository is the **host**. The reusable authoring and rendering engine lives
in the `rag-data-synthesizer/` git submodule and is treated as **read-only**.
Scenario content lives under `scenarios/<slug>/` and belongs to exactly one
Coordinator.

## Topology

```
You (Authority)
 │
 ▼
Hypervisor
 │   instantiates, orients, adjudicates, verifies, relays
 ▼
Primary Coordinator
 │   owns one scenario: plan, ledger, stages, integration, approval
 ├──────────────┬──────────────┐
 ▼              ▼              ▼
Author(s)    Reviewer(s)    Author(s)
```

Only the Hypervisor spawns Coordinators. Only a Coordinator spawns Authors and
Reviewers. Authors and Reviewers are leaves: they never spawn and never
communicate sideways.

## The protocol in one paragraph

Every agent runs the same two-phase handshake. On launch it receives an
**assignment envelope**, enters a read-only **interrogation** phase, and reports
its understanding plus any blocking questions. Its parent **adjudicates** those
questions (escalating material ones to the level above) and returns a
**resolution envelope**. The same child session then executes its bounded work
and returns a **completion report**. Routine fictional decisions are resolved at
the lowest competent level; only material decisions travel up.

The **top seat is the exception**. The primary Hypervisor has no parent agent, so
it returns an `orientation_report` instead of an `interrogation_report`: scope,
constraints, acceptance criteria, role-boundary notes, delegated artifacts, and
blocking questions. It does not draft the Coordinator's deliverables. "Frame,
don't fill."

## Repository layout

```
README.md                       this file
AGENTS.md                       binding rules loaded by every agent
docs/
  hypervisor-protocol.md        state machine, envelopes, gates, failure modes
  scenario-isolation.md         one-scenario-per-coordinator and concurrency rules
.opencode/
  opencode.json                 project config (subagent depth)
  agents/
    hypervisor.md               top seat: frames scope, spawns Coordinators, verifies, proposes rules
    coordinator.md              one scenario: plan, ledger, stages, integration
    author.md                   bounded Markdown author
    reviewer.md                 read-only independent reviewer
    superdo.md                  break-glass only; not used in supervised runs
scripts/
  render_scenario.py            repo-root render wrapper (anchors engine output root)
todo/hypervisor/                run orders for the Hypervisor
rag-data-synthesizer/           read-only engine (git submodule)
scenarios/
  <slug>/                       one Coordinator's exclusive workspace
    BRIEF.md
    corpus.yml
    staff.yml
    fact-ledger.yaml
    documents/markdown/
    documents/pdf/
    evaluation/MATRIX.md
    reports/
```

## What a run produces

For each scenario: a brief, staff registry, corpus plan, fact ledger, approved
Markdown sources, rendered PDFs, a document index, a rendering provenance report,
and a `(Query × Capability)` golden matrix. The matrix is human-authored during
corpus validation and later frozen as integer golden vectors for a deterministic
appliance.

## Ground rules

The complete rules are in [`AGENTS.md`](AGENTS.md). In short:

- Interrogate before executing; the first phase is read-only.
- Never communicate sideways; all questions go to your parent.
- Stay inside your assignment's scope and your scenario directory.
- Authors do not approve; Reviewers do not edit; Coordinators do not write prose;
  the Hypervisor does none of the work.
- **Frame, don't fill.** The Hypervisor defines form, acceptance, and gates; the
  Coordinator owns the brief, plan, staff, ledger, inventory, and matrix.
- The ledger governs. Never invent a fact; intentional unknowns stay unknown.
- **No external grounding below the Hypervisor.** No web search, web fetch,
  browser, MCP, or outside source. Every scenario fact is invented by the model
  and recorded in the ledger; the Hypervisor may use web tools for tooling
  questions only.
- The engine submodule and `LICENSE` are read-only.
- Fiction only. No real people, businesses, or data.

## Current status

- Engine submodule: added and read-only.
- Seat profiles: `hypervisor`, `coordinator`, `author`, `reviewer` defined with
  hard permission boundaries; `superdo` retained as break-glass only.
- Depth probe: passed (`subagent_depth: 3`).
- Cafe Marte: stages 1–5a complete and verified; official render (5b) pending the
  repo-root render wrapper.
- Scale-out: after Cafe Marte, two concurrent Coordinators on two new concepts.

## Documentation

- [AGENTS.md](AGENTS.md) — binding rules for all agents.
- [docs/hypervisor-protocol.md](docs/hypervisor-protocol.md) — protocol detail.
- [docs/scenario-isolation.md](docs/scenario-isolation.md) — isolation and concurrency.
- `rag-data-synthesizer/docs/corpus-generation-workflow.md` — the upstream
  authoring workflow this experiment supervises.
