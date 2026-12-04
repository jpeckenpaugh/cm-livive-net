# Hypervisor Protocol

Binding detail for the supervised multi-agent workflow. `AGENTS.md` is the short
form; this file is the full contract.

## 1. Topology

```
Level 0  Human Authority
           │  material decisions, world truth, scope
Level 1  Hypervisor
           │  instantiate · orient · adjudicate · verify · relay
Level 2  Primary Coordinator
           │  one scenario: plan, ledger, stages, integration, approval
Level 3  Authors / Reviewers
           │  bounded work units; leaves
```

Only the Hypervisor spawns Coordinators. Only a Coordinator spawns Authors and
Reviewers. Leaves never spawn. No sibling communication exists.

## 2. The state machine

```
ASSIGN ──► INTERROGATE ──► ADJUDICATE ──► EXECUTE ──► VERIFY ──► ACCEPT
                │               │                        │
                │               └── hold ──► (stop)      └── revise ──┐
                └── blocked ──► escalate                              │
                                    ▲                                  │
                                    └──────────────────────────────────┘
```

| State | Actor | Allowed | Output |
|---|---|---|---|
| **ASSIGN** | parent | construct envelope | assignment |
| **INTERROGATE** | child | read, search, read-only shell | interrogation report |
| **ADJUDICATE** | parent | decide, escalate material | resolution |
| **EXECUTE** | child | act inside resolved scope | draft artifacts |
| **VERIFY** | parent | inspect evidence, run checks | accept / revise |
| **ACCEPT** | parent | record, integrate | completion handoff |

Rules:

- **Interrogation is read-only.** No create, edit, move, or delete.
- **EXECUTE continues the same child session.** Never re-instantiate to avoid
  losing the questions, assumptions, and decisions that led to the scope.
- **Two consecutive revise loops** on the same defect escalate one level.
- **VERIFY is the parent's job.** A child never certifies its own work.
- **The top seat orients; it does not interrogate.** The primary Hypervisor's
  first output is an `orientation_report` (§3.0), never a draft of a child's
  deliverables.

## 3. Envelopes

All four messages are structured. Free-form handoffs are rejected.

### 3.0 Orientation report (top seat only)

The primary Hypervisor has no parent agent, so it does not produce an
`interrogation_report`. Its first output is an `orientation_report`:

```yaml
orientation_report:
  scenario: cafe-marte
  understood_scope: >
    Restate the Authority's scope in your own words.
  binding_constraints:
    - rule or fixed decision that limits the run
  acceptance_criteria:
    - checkable condition for the finished scenario
  role_boundary_notes:
    - what remains Coordinator-owned and is therefore only delegated
  delegated_artifacts:
    - BRIEF.md, corpus.yml, staff.yml, fact-ledger.yaml, evaluation/MATRIX.md
  questions:
    - id: Q1
      question: ...
      why_blocking: ...
      options: [ ... ]
      recommendation: ...
  readiness: ready | blocked
```

An `orientation_report` contains **no** proposed brief, org chart, document
inventory, ledger entries, or matrix cells. Those are Coordinator-owned. A
child's `interrogation_report` (§3.2) is different: a Coordinator is expected to
propose those artifacts because it owns them.

### 3.1 Assignment

```yaml
assignment:
  id: A-001
  scenario: cafe-marte
  role: coordinator | author | reviewer
  phase: interrogate
  objective: >
    One paragraph. What outcome, not how.
  inputs:
    - path/or/id
  scope:
    - paths, document IDs, ledger ranges this agent may touch
  exclusions:
    - what it explicitly must not touch
  deliverables:
    - artifact and format
  acceptance:
    - checkable conditions
  escalation_policy: >
    What is routine and resolved locally; what is material and goes up.
  prior_decisions:
    - id: D-001
      decision: ...
      authority: coordinator | hypervisor | authority
```

### 3.2 Interrogation report

```yaml
interrogation_report:
  assignment_id: A-001
  understood_scope: >
    Restate the assignment in your own words.
  files_probed:
    - path
  assumptions:
    - assumption
  questions:
    - id: Q1
      question: ...
      why_blocking: ...
      options: [ ... ]
      recommendation: ...
  blockers:
    - blocker
  readiness: ready | blocked
```

No edits may accompany this report.

### 3.3 Resolution

```yaml
resolution:
  assignment_id: A-001
  decisions:
    - question_id: Q1
      decision: ...
      authority: coordinator | hypervisor | authority
      rationale: ...
  scope_changes:
    - add/remove ...
  gate: go | hold
```

`hold` means stop and wait. `go` means execute only the resolved scope.

### 3.4 Completion report

```yaml
completion_report:
  assignment_id: A-001
  artifacts:
    - path
  evidence:
    - path, ID, hash, or ledger entry supporting a claim
  checks_performed:
    - check and result
  files_changed:
    - git status --short output
  open_items:
    - item and owner
  handoff_notes: >
    What the next level needs to know, including anything that changed scope.
```

## 4. Gates

A gate is a decision the parent records before the next stage starts.

| Gate | After | Passes when |
|---|---|---|
| **G0a Seat** | before first output | the session's `agent` is `hypervisor`, verified externally via `GET /api/session/<id>`; self-attestation does not pass |
| **G0b Boundary** | before assignment | orientation contains no scenario content; no files under `scenarios/` |
| **G0 Depth** | environment probe | a Coordinator can spawn a worker |
| **G1 Interrogation** | assignment | every blocking question has a decision or is explicitly deferred |
| **G2 Foundation** | stage 1 docs | governance, IDs, access model, shared conventions reconciled |
| **G3 Dependents** | stages 2–4 | exceptions, amendments, and records respect their prerequisites |
| **G4 Review** | independent review | findings resolved or explicitly accepted; integration audit clean |
| **G5 Approval** | ledger + docs | canonical facts, unknowns, and conflicts agree across sources |
| **G6 Render** | PDFs + matrix | hashes match, links resolve, matrix cells verified |
| **G7 Cross-scenario** | multi-scenario runs | cross-entity, temporal, and comment-box containment rows verified; no sibling fact leak |
| **G8 Seal** | after G7 (HITL) | nested Merkle manifest verified; annotated tag applied and pushed |

A failed gate never proceeds on verbal assurance; it proceeds on evidence.

## 5. Escalation

| Level | May decide | Examples |
|---|---|---|
| Author ↔ Coordinator | wording, local detail, formatting, in-scope procedure steps | sentence order, table layout, which approved fact to cite |
| Coordinator | routine fictional design already delegated by the brief | venue names, shift labels, document ordering |
| Hypervisor | canonical truth, scope, gates, cross-role conflicts | changing a price, resolving author-vs-reviewer contradiction, accepting a gap |
| Human Authority | world-changing choices, budget, anything outside the brief | currency, setting, product direction, synthetic-vs-real boundaries |

Escalate with the question, the options, and a recommendation — never with an
open-ended "what should I do?".

## 6. Knowledge provenance and tool boundaries

The experiment minimises entropy: below the Hypervisor, agents must not consult
outside sources. Every scenario fact is invented by the model and recorded in the
ledger. This is enforced by **permissions**, not just by instruction.

| Seat | Local read | Edit | Shell | Subagent | Web / browser / MCP |
|---|---|---|---|---|---|
| **Hypervisor** | all | `reports/hypervisor/**` only; rule changes proposed | yes | `coordinator` only | allowed for tooling only, never for content |
| **Coordinator** | all | plan, staff, ledger, brand, reports, evaluation under its scenario | narrow allowlist (git status/diff/log, ls, renderer) | `author`, `reviewer` | **denied** |
| **Author** | all | `scenarios/**/documents/markdown/**` only | denied | denied | **denied** |
| **Reviewer** | all | denied | denied | denied | **denied** |

Consequences:

- The Hypervisor cannot edit `scenarios/`; it cannot quietly become an author.
- The Coordinator cannot edit `documents/markdown/`; it cannot write source prose.
- Authors cannot approve or spawn; Reviewers cannot edit or spawn.
- `execute` (Code Mode) is unavailable to the Coordinator and below, which also
  removes the browser and `google_search` surfaces.
- No MCP server is configured; none may be added for scenario work.

Shell allowlists match **single commands**. Compound commands, pipes, `&&`, `;`,
`find`, `echo`, and command substitution are rejected. Use `read`/`glob`/`grep`
for discovery, and run only the exact allowlisted commands.

### Artifact ownership

| Artifact | Owner | Hypervisor may |
|---|---|---|
| `BRIEF.md`, `corpus.yml`, `staff.yml`, `fact-ledger.yaml`, `evaluation/MATRIX.md` | Coordinator | read and verify only |
| `documents/markdown/**` | Author | read and spot-check only |
| reviewer findings | Reviewer | read and verify only |
| `AGENTS.md`, `docs/**`, `.opencode/**` | Human Authority | propose only |
| `docs/aurelia-commons.md` (shared geography) | Human Authority | read and verify only; propose changes |
| `reports/hypervisor/**`, gate decisions | Hypervisor | write |

A pre-populated scenario artifact is a boundary breach even if labelled
"proposed." The Coordinator must independently derive and own it.

Matrix rows that depend on rendered pages are verified from page-marked text
produced by `scripts/extract_pdf_text.py` and kept under
`scenarios/<slug>/reports/pagetext/`, outside the ingestion tree.

If a task appears to require an outside source, the correct response is to stop
and escalate. The answer is either already in the corpus, deliberately unknown,
or a decision for the Authority.

## 7. Verification by the Hypervisor

The Hypervisor does not re-author or re-review. It verifies **process evidence**:

1. **Completeness** — every required envelope field is present.
2. **Scope compliance** — `files_changed` is confined to the assignment's scope and the scenario directory.
3. **Evidence resolution** — every cited path/ID/hash exists.
4. **Separation of duties** — authors did not approve; reviewers did not edit; the Coordinator did not write prose.
5. **Gate integrity** — the gate evidence supports the claimed pass.
6. **Matrix consistency** — each `(Query × Capability)` cell traces to a ledger entry.
7. **No unverified relay** — a child's claim is accepted only if its evidence checks out.

Spot-checking content is allowed only to validate a claim, never to replace the
role that should have produced it.

## 8. Failure modes and responses

| Failure | Symptom | Response |
|---|---|---|
| **Collapse** | Hypervisor starts authoring or reviewing | stop; return the work to the correct role; log it |
| **Helpful overreach / role capture** | Hypervisor produces Coordinator artifacts because the Authority asked for a plan | stop; discard the draft; convert the request into a Coordinator assignment; log the boundary note |
| **Boundary breach** | author approves, reviewer edits | reject the artifact; re-run with a corrected envelope; treat as failed round |
| **Context loss** | child re-instantiated instead of continued | require `sessionID` continuation; if lost, restart from interrogation |
| **Sideways channel** | child cites a sibling directly | reject; route through the parent |
| **Phantom fact** | value absent from the ledger | reject; add to omissions or escalate |
| **Scope creep** | edits outside `scenarios/<slug>/` | revert; report; tighten exclusions |
| **Premature execution** | edits during interrogation | discard; re-run interrogation clean |
| **Seat mismatch / self-attestation** | session agent is `build` or another default; orientation claims G0a pass from reading the profile | discard the run; verify via `GET /api/session/<id>`; relaunch with the correct agent |
| **Unverified relay** | parent repeats a child claim without evidence | hold acceptance until evidence is produced |

## 9. Round structure

| Round | Hypervisor | Coordinator |
|---|---|---|
| R0 | spawn Coordinator with assignment | interrogate, report questions |
| R1 | adjudicate; escalate material; return resolution | — |
| R2 | — | spawn Authors/Reviewers; run their handshakes |
| R3 | verify completion evidence; accept or return | integrate, report |
| R4 | relay to Authority; record gate | — |

The Hypervisor's turn ends when it has either a verified report or an escalation.
There is no continuous background watching; visibility is through reports.

## 10. Minimum acceptance checklist

- [ ] Session agent is `hypervisor` (G0a), verified via `GET /api/session/<id>`.
- [ ] Orientation contains no scenario content and no `scenarios/` files exist (G0b).
- [ ] G7 cross-scenario verified for multi-scenario runs.
- [ ] HITL seal applied after G7 for a release.
- [ ] Assignment, interrogation, resolution, and completion envelopes all present.
- [ ] Every blocking question has a decision with an authority.
- [ ] Interrogation phase produced no file changes.
- [ ] `files_changed` is inside the assignment scope.
- [ ] Deliverables match the acceptance list.
- [ ] Evidence resolves.
- [ ] No role performed another role's function.
- [ ] Gate decision recorded with evidence.
