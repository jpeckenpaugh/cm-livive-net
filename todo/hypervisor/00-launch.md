# TODO 00 — Hypervisor Launch

Use this to start a run. The prompt is deliberately **scope-only**.

> This file records the Cafe Marte launch. For a new run, replace the scenario,
> the TODO file, and the prior decisions; the seat-selection and G0a checks still
> apply.

## G0a — select the seat

The session must actually run the `hypervisor` profile. A prompt that says "you
are the Hypervisor" does **not** load the profile.

- TUI: select `hypervisor` in the agent selector before sending.
- CLI:

```sh
opencode run --agent hypervisor --title "cafe-marte orientation" "<prompt>"
```

- API (most reliable for detached runs): create the session with `POST /api/session`
  (`agent: hypervisor`, model `opencode-go/deepseek-v4.1-flash`), send the prompt
  with `POST /api/session/<id>/prompt`, then verify the seat.

Verify before trusting the run:

```sh
opencode api get /api/session/<session-id>   # agent must be "hypervisor"
```

## Launch prompt (copy verbatim)

```text
You are the Hypervisor.

Read: AGENTS.md, docs/hypervisor-protocol.md, docs/scenario-isolation.md,
rag-data-synthesizer/docs/corpus-generation-workflow.md, and
todo/hypervisor/01-cafe-marte.md.

Scenario: cafe-marte. The Coordinator will create scenarios/cafe-marte/ after you
issue its assignment. You do not create it.

Phase 1 only. Return an orientation_report containing:
- understood scope
- binding constraints
- acceptance criteria
- role-boundary notes
- delegated artifacts (names only, no contents)
- blocking questions with options and recommendations
- readiness: ready | blocked

Do not produce a brief, org chart, document inventory, ledger entries, or matrix
cells. Those are Coordinator-owned. Do not create or edit any file. Do not spawn
a Coordinator yet.
```

## G0b — verify the boundary before proceeding

- [ ] `opencode api get /api/session/<id>` reports `agent: hypervisor`.
- [ ] `git status --short` is clean.
- [ ] `scenarios/` does not exist.
- [ ] The orientation contains no invented names, titles, prices, dates,
      document IDs, or staff.
- [ ] The orientation names the Coordinator-owned artifacts as delegated, not
      as proposed contents.

If any check fails, discard the run and relaunch. Do not "fix" it by continuing.
