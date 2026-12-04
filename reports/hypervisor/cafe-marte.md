# Hypervisor Round Log — cafe-marte

Top-seat run. Authority = HITL. Coordinator seat: `coordinator`. Prefix `CM-`.
Scope envelope: `todo/hypervisor/01-cafe-marte.md` (Authority decision D-001).

---

## R0 — Orientation + assignment A-001

- **Hypervisor session:** `ses_dc057f734ffef4n1afJ7D2ptCm` (agent `hypervisor`,
  model `opencode-go/deepseek-v4.1-flash`), confirmed by the Authority.
  Superseded/discarded: `ses_dc05a4a60ffezu2vKTQEyXRB3u`.
- **Gate G0a (Seat loaded):** pass — Authority-attested.
- **Gate G0b (Boundary clean):** pass — orientation contained no scenario content;
  `git status --short` empty; `scenarios/` absent.
- **Orientation decisions (Authority, `gate: go`):**
  - D-001 Q1(b) — TODO 01 is the complete scope envelope; Coordinator derives and
    owns BRIEF.md; principle-level design choices return to the Authority for veto
    before prose.
  - D-002 Q2(a) — behaviour legend fixed by the Authority: `A`, `AΦ`, `C`, `C*`,
    `P`, `X`, `∅`, `O`.
  - D-003 Q3(a) — world constants fixed: Aurelia Commons; Marte scrip (MSC),
    100 ticks; Marte Standard Sol (MSS); snapshot Sol 4129. No neighbouring-entity
    facts.
  - D-004 Q4(a) — environment authorized **after G1**: root `.venv` from
    `/Users/jarad/.local/bin/python3.14`, requirements installed, Pango if needed,
    smoke render, versions recorded. Engine untouched. No commit.
  - D-005 Q5(a) — `brand.yml` in scope; no illustrations; render without
    `--illustrations-yaml`.
  - D-006 Q6(a) — seat confirmed (see above).
- **Assignment issued:** A-001, role `coordinator`, phase `interrogate`.
- **Child spawned:** agent `coordinator`, session `ses_dc0512ed0ffeF3nuaHzf8MJp6D`.

---

## R1 — Coordinator interrogation received; adjudication

- **Interrogation report:** complete envelope; readiness `ready`; six blocking
  questions (Q1–Q6). Proposed designs delivered as Coordinator-owned proposals:
  brief principles P1–P12, 10-document inventory, 6-person staff registry, ledger
  schema with CME-001…CME-015, staged schedule with G2–G6, 13-query matrix
  skeleton.
- **Independent verification performed by the Hypervisor (not accepted on
  assurance):**
  - `git status --short` — empty.
  - `scenarios/` — absent.
  - Child session ID present; child could not self-report a session ID (runtime
    does not expose it to the child) — parent supplies it.
  - Content spot-check limited to verifying that the arbitration arithmetic the
    Coordinator claims is internally consistent (sums and subsidy maths), per
    protocol §7 (spot-check to validate a claim, never to re-author).
- **Gate G1 (Interrogation):** pass on the zero-change and completeness checks;
  decisions below; two items routed up.
- **Adjudicated at Hypervisor level:**
  - Q1 visibility lattice — **approved as proposed** (public; staff; ops as a
    chain; hr and finance each public + own; hr/finance mutually disjoint and
    neither sees ops or staff). This is the reading that makes the amendment wire
    testable without granting staff any ops view.
  - Q3 dual-current view-local model — **approved as proposed**. Marking the base
    `superseded` would demote staff truth to a stale copy and hollow out the wire.
  - Q4 intentional-unknown set IU-1/IU-2/IU-3 — **accepted as proposed**, with the
    standing rule that accepting a gap is a Hypervisor-level decision recorded
    here, and that no document may reconstruct a missing artifact's contents.
  - Q6 geography deferral — **approved**: the scenario states the settlement name
    only; no street, landmark, or neighbour fact; shared geography stays with the
    later Hypervisor-owned registry.
- **Escalated to the Authority (cannot be resolved below it):**
  - Q2 — the invented canonical values (refill/waste base and amended limits,
  base and promo prices, budget, redemption and subsidy figures, certificate
  pointer, pending quiet hour). Structurally consistent; but these are the content
  of the wires and the Authority reserved a veto on brief principles P4–P6, so
  they travel with that veto rather than being ratified by me alone.
  - Q5 — the Coordinator child session reports shell permission denied despite
    the seat profile granting a narrow allowlist (`git status`, `git diff`,
    `git log`, `ls`, renderer). Consequences: no self-run `git status` evidence
    and no renderer invocation from stage 5. Config inspected
    (`.opencode/opencode.json`, `.opencode/agents/coordinator.md`) — profile
    allows the actions, so this looks like a runtime grant problem, not a
    rulebook problem. The rulebook and `.opencode/**` are Authority-owned; I do
    not edit them.
- **Gate status:** **hold** on execution. Prose does not begin until the Authority
  returns the brief-principle veto decision (Q2/P4–P6) and the Q5 tooling decision.
  Environment preparation (D-004) is authorized but not yet started because it was
  conditioned on G1 being a `go`; it starts immediately on release.
- **Files written:** this log only.

### R1 resolution (Authority: "go — implement your preferred choices")

- **E1 resolved (Authority, D-007):** the invented wire values are approved as
  proposed. Values become canonical on Coordinator acceptance; they are not mine
  to change later without an Authority decision. Arithmetic spot-check recorded
  above.
- **E2 resolved (Authority, D-008):** option A — the narrow Coordinator shell
  allowlist is confirmed as the intended grant; the Coordinator re-probes with a
  bare `ls` at the start of execution and escalates immediately if the denial
  persists. Option B (Hypervisor renders on the Coordinator's behalf) is not
  taken.
- **Gate G1:** `go` for stages 1–3, with a mandatory checkpoint report at G2.
- **Gate release condition met:** Authority veto exercised as acceptance; prose
  may begin.

---

## Environment build (Authority decision D-004, executed after G1)

Interpreter `/Users/jarad/.local/bin/python3.14` → repo-root `.venv`.

| Component | Version |
|---|---|
| Python | 3.14.8 |
| WeasyPrint | 70.0 |
| pypdf | 6.19.0 |
| PyYAML | 6.0.3 |
| mistune | 3.3.4 |
| Pillow | 12.3.0 |
| Pango (host, Homebrew) | 1.58.2 |
| Platform | macOS-27.0.1-arm64-arm-64bit-Mach-O |

- Installed from `rag-data-synthesizer/requirements.txt` only. Engine submodule
  untouched (`git status` in the submodule clean); its venv and LICENSE not
  modified.
- **Shader/macOS shim, recorded as provenance:** WeasyPrint 70 resolves
  `libgobject-2.0-0` through dyld, which requires Homebrew's lib directory on the
  fallback path at process start. Added `.venv/lib/python3.14/site-packages/
  sitecustomize.py` which prepends `/opt/homebrew/lib` to
  `DYLD_FALLBACK_LIBRARY_PATH` and re-executes the interpreter once (guarded,
  idempotent, no-op if the path is absent). Scope: repo-root `.venv` only. No
  engine or rulebook file changed.
- Smoke render executed and then deleted: 1 page, text extractable, collection
  fields populated, report written. `.venv/` self-ignores via its own
  `.gitignore`, so the run's only working-tree change remains `?? reports/`.
- **Tooling defect found (escalated, not repaired by me):**
  `render_pdfs.py` hardcodes `repo_root = Path(__file__).resolve().parents[1]`,
  i.e. the engine submodule directory, and refuses any `--output-dir` outside it.
  Scenarios live outside the engine, and the engine is read-only, so the
  documented render commands in `docs/scenario-isolation.md` §4 and
  `.opencode/agents/coordinator.md` cannot succeed in this repository. The
  pipeline itself is sound: with `repo_root` anchored at the repository root the
  render completes and the report is correct. A one-argument fix (an explicit
  `--repo-root`, defaulting to the current behaviour) is needed upstream, or an
  Authority-authorized Hypervisor-owned wrapper outside the engine. I will not
  edit `rag-data-synthesizer/**` and will not create a new script without
  authorization.

---

## R2 — G2 checkpoint verified (stages 1–2)

- **Coordinator returned:** G2 checkpoint report with per-child sessions A-002…A-006
  (`ses_dc0427e2…`, `ses_dc03e51c…`, `ses_dc03a3b7…`, `ses_dc0373a3…`,
  `ses_dc034334…`), stopped on schedule, no stage-3 work, no Reviewers, no
  approval record, no PDFs.
- **Verified by me (independent, not acceptance on assurance):**
  - `git status --short --untracked-files=all`: inside the scenario, exactly
    `BRIEF.md`, `corpus.yml`, `staff.yml`, `fact-ledger.yaml`, 7 Markdown sources,
    `reports/progress.md`. Outside it, only my own log. Engine submodule clean.
  - YAML parse: `corpus.yml`, `staff.yml`, `fact-ledger.yaml` all load.
  - Inventory: 7 registered + 3 planned = 10; IDs unique; all `CM-`; scopes
    limited to the five capabilities; hr and finance each single-scope and
    mutually disjoint.
  - Front matter: all 7 sources carry the full required key set and agree with
    `corpus.yml` on access scope, authority and lifecycle.
  - Authored-by mapping: every document author resolves to a `staff.yml` entry.
  - **Leakage spot-check (HTML comments and front matter stripped, matching what
    the renderer will emit):** no amended refill/waste value, no `Sol 4127`
    window, no `936/468/600`, no `CAL-4126` value, no HR pay band or leave term
    and no canonical price appears in any document outside the capability that
    owns it. The one arithmetic exposure — an observed till amount in a
    staff-visible shift note — is explicitly framed as an observed amount that
    settles nothing, which is the intended partial-conflict state.
  - Unresolved entries CME-009 / CME-011 / CME-014 each carry an explicit
    non-inference instruction and named affected documents.
  - Drafting notes: each source ends in an HTML-commented block, so it is dropped
    at render. Note for G6 — the renderer's own strip rule targets a
    `**Drafting basis:**` bold marker, not this comment; the comment is doing the
    work, so any future edit must keep the block inside the comment.
  - Separation of duties: 5 distinct Author sessions for 7 documents, none of
    them the Coordinator's; no Reviewer session yet; no approval artifact exists.
- **Gate G2: pass.** Released stage 3 and stage 4 with four carried watch items:
  not-started lifecycle labels, the `cites_external_artifact` link lacking an
  explicit artifact ID, keeping the amendment out of staff-visible text, and the
  drafting-comment convention.
- **Open escalation (blocks G6 only):** renderer `repo_root` defect. Three viable
  routes — upstream one-argument patch to the engine (Authority owns the
  submodule), a new allowlist entry for an Authority-authorized wrapper outside
  the engine, or a recorded Hypervisor break-glass render. Stages 3–4 do not need
  a renderer, so they proceed.

---

## R3 — G4 verification (stages 3–4): RETURNED, one defect

- **Coordinator returned:** G4 checkpoint. 10 sources; authors A-002…A-009 in
  distinct sessions; reviewers A-010…A-013 (`ses_dc0249b15…`, `ses_dc01e9f31…`,
  `ses_dc0185926…`, `ses_dc011e20a…`); revisions R-001…R-007 returned to owning
  authors; 29 findings, all resolved or explicitly accepted; integration audit
  reported. No approval record, no matrix, no PDFs, no `pdf/` directory.
- **Verified by me:**
  - Write confinement intact; engine clean; no `evaluation/` directory; no
    approval artifact; only `reports/progress.md` under reports.
  - 10 registered documents, all `reconciled`, unique `CM-` IDs, five scopes,
    hr/finance disjoint; front matter complete on all ten and agreeing with
    `corpus.yml`.
  - Ledger 22 entries; CME-009 / CME-011 / CME-014 still `unresolved` with
    non-inference instructions.
  - Findings table present with per-finding severity, evidence and disposition;
    the four major continuity findings were fixed in the owning documents by
    their authors, not by the Coordinator.
  - Reconciliation arithmetic re-derived from the rendered text and correct:
    `4.00 − 0.50 = 3.50`, `9 × 120 = 1080 ≥ 936`, `936 × 0.50 = 468`,
    `600 − 468 = 132`, and the 0.50 advertised-vs-approved gap distinguished
    from the 1.00 standard-vs-advertised gap.
- **Hypervisor probe render (disclosed):** to verify rather than assume, I
  rendered all ten sources into a scratch directory inside `.venv` using the
  anchored `repo_root` (no scenario output written, no `rendering.json`, scratch
  artifacts deleted afterwards). All ten render, 2–7 pages, extractable text.
- **Defect D-1 found (blocking):** every source carries a `## Drafting basis`
  block wrapped in an HTML comment, on the assumption that the renderer drops it.
  It does not: the engine builds its Markdown renderer with `escape=True`, so the
  comment is emitted as literal text. The extracted PDFs contain the whole
  coordinator basis — ledger IDs, design rationale, and the literal string
  `excluded from render`. No restricted *value* crosses a capability boundary
  (checked: no finance figure, price, HR term or amended count appears outside
  its owning capability), but this is internal working text and literal markup
  inside an ingestion corpus, which the upstream workflow explicitly forbids.
- **Also recorded:** front matter renders as a metadata panel (ID, status,
  version, effective date, access scope, site scope) but relationships do not
  render, so the amendment window does not reach the staff PDF. The renderer's
  own `remove_coordinator_note` strip rule only fires on a bare trailing bold
  marker with nothing after it, so it is not a usable exclusion mechanism for a
  multi-line note.
- **Gate G4: return for a single mechanical revision.** Review quality, separation
  of duties and integration are accepted; the sources are not production-clean.
  Stage 5 stays unreleased until resubmission passes.

---

## R4 — G4 resubmission verified: PASS

- **Coordinator fix:** all ten trailing drafting blocks deleted from
  `documents/markdown/`; text retained one file per document under
  `scenarios/cafe-marte/reports/drafting-basis/`; `progress.md` indexes them and
  records R-008.
- **Verified by me, by re-rendering rather than by reading the claim:**
  - Source scan for `Drafting`, `<!--`, `-->`, `CME-`, `BRIEF.md`, `corpus.yml`,
    `excluded from render`, `coordinator review`: zero matches in any source.
  - Ten basis files exist; `reports/` holds `progress.md` and `drafting-basis/`.
  - All ten re-render; extracted text contains no internal working text, no
    comment markup, no ledger IDs. Page counts 2–6.
  - Capability leakage re-scan on the rendered text: the only matches outside
    the owning capability are `five capability scopes` in the governance
    document and a `4.2` clause number next to the word "refill". Both are false
    positives. No amended count, price, finance figure or HR term crosses a
    boundary.
- **Adjudicated:** the two public notices end at their fiction notice rather than
  a revision record. Accepted — a revision record on a one-page public notice is
  a design choice, the style review accepted it, and the acceptance intent was
  "no internal working text after the last controlled section", which holds.
- **Gate G4: pass.** Stage 5a released (approval record, evaluation matrix,
  document index). Stage 5b (official render into the scenario, rendering report,
  hash verification) held on the renderer decision.
- **Environment note:** the Coordinator's shell worked in this and the previous
  round, so the Q5 denial did not recur.

---

## R5 — Stage 5a verified (approval + matrix)

- **Coordinator delivered:** `reports/content-approval.md`,
  `evaluation/MATRIX.md`; document index deliberately deferred to the renderer
  rather than hand-written with links to PDFs that do not exist.
- **Verified by me:**
  - Matrix: 13 query blocks × 5 capability rows = 65 cells; only the eight D-002
    codes appear; zero cells without a trace; every trace is a ledger ID that
    exists (CME-001…CME-022); no unknown IDs.
  - Approval record: five sections; per-document decisions; accepted findings
    listed by ID; the three unresolved entries preserved; explicit disclaimer
    that approval does not certify rendering, hashes or page verification.
  - No `documents/pdf/`, no `rendering.json`, no PDF under the scenario; no
    render attempted.
  - Write confinement intact; engine clean; coordinator wrote no prose.
- **Gate G5 (partial):** ledger, sources and matrix agree at source level;
  matrix-versus-page verification deferred to G6 by design.
- **Blocked on:** the renderer decision. Stage 5b cannot start until a render
  path exists that keeps the render Coordinator-owned.

---

## R6 — Stage 5b render, verification, and close-out

- **Authority decisions:** D-009 route A (wrapper `scripts/render_scenario.py` at
  commit `9ae6b11`, allowlist extended, engine unchanged). D-010 keep fiction
  notices and footer. D-011 no `brand.yml`. D-012 sync plan artifacts after
  render.
- **Wrapper verified read-only before release:** read the file — it loads the
  engine module and points the engine's permitted root at the repository root,
  then delegates to the engine CLI; ran `--help`; smoke-rendered one document into
  a scratch directory inside the repository and deleted it. I did not run the
  official render.
- **Coordinator render:** exactly one invocation, the exact command, no brand
  and no illustrations argument. Ten PDFs, generated index, `rendering.json`.
- **Verified by me, independently:**
  - 10 PDFs, one per document ID, no extras; page counts match the report
    (5/4/3/2/2/5/5/4/3/6 = 39 pages).
  - All ten PDF SHA-256 values match `rendering.json`; all ten source hashes
    still match, so no prose was edited after the render.
  - 10/10 index links resolve; index sits outside the PDF ingestion directory.
  - Extracted page text: no `Drafting`, no comment markup, no `CME-`, no
    `BRIEF.md`/`corpus.yml`, no `excluded from render`, no coordinator text.
  - Capability leakage on page text: the only non-owned matches are false
    positives (a clause number beside the word "refill"; a "pay bands" disclaimer
    and the accepted 3.50 till observation). No amended count, canonical price,
    finance figure or HR term appears outside its owning capability.
  - Fiction notice and page footer present on all ten (D-010).
  - Write confinement intact; engine clean; no commit.
- **Seat gap hit and worked around transparently:** the Coordinator cannot ingest
  PDFs and its shell allowlist denies text extraction, so it reported the 65 cells
  as unverified rather than inventing page numbers — correct behaviour. I produced
  the extraction (pypdf, one file per document, page markers preserved, at
  `.venv/_pagetext/`) and the Coordinator did the verification from it.
- **Matrix verification accepted:** 60/65 cells page-verified; the 5 remaining are
  the out-of-domain row, which has no page to point at. Spot-checked the
  Coordinator's citations against my own extraction: STF-001 p2/p3, OPS-001 p2,
  PUB-001 p1, FIN-001 p2–3, FIN-002 p4, OPS-002 p2–3, HR-001 p3, ADM-001 p3 all
  held.
- **Gate G6: pass.**
- **Deliverables:** `reports/hypervisor/cafe-marte.md` (this log) and
  `reports/hypervisor/cafe-marte-hitl-pack.md`.

---

## R7 — Status-sync correction (R-009) verified; release recorded

- **Authority held the release** on two stale control artifacts: `progress.md`
  header and blockquote still described a G4 stop and denied that approval had been
  issued; `corpus.yml` `drafting_workflow.release_scope` was `stages_1_4` with live
  "stop after stage 4" imperatives. Both confirmed by me before instructing.
- **Bounded correction authorised:** control fields only; no source prose, PDF,
  ledger, matrix or approval-record edits; no render, no report-only pass.
- **Coordinator did (R-009):** `progress.md` header, status and blockquote updated,
  the "not created" line made accurate, the G4-era section marked historical;
  `corpus.yml` `drafting_workflow.release_scope` set to `stage_5b_complete` with a
  new `release_stop`, and the original plan stops retained verbatim behind
  `stops_historical: true` plus a `stops_note`; `BRIEF.md` status line, stage
  narrative, rendering bullet, decision record and acceptance updated. It disclosed
  two edits beyond the literal permission (a progress section-1 line and the G4-era
  section-8 bullets), both status text that would otherwise have contradicted the
  required completion state. **Accepted as within intent and recorded here rather
  than treated as a breach.**
- **Verified by me:**
  - 20/20 hashes match `rendering.json` (10 sources, 10 PDFs). The render stands.
  - Stale-phrase scan across the three control artifacts: no "not released", no
    "no corpus content approval", no `stages_1_4`, no "deferred until stage 5", no
    "awaiting G4". The only surviving phrase is the original "Stop after stage 4"
    bullet, which is explicitly flagged historical and superseded.
  - All three artifacts state stages 1–5b complete and G6 passed; `corpus.yml`
    top-level `release_scope` and `corpus_approval_state` still agree.
  - Matrix untouched (12 verified query rows); ledger untouched (22 entries, the
    same three unresolved); approval record untouched.
  - Nothing outside `scenarios/cafe-marte/` except my two report files; engine
    clean; HEAD unchanged at `9ae6b11`.
- **Release decision (Hypervisor, ACCEPT):** gates G0–G6 passed on evidence; all
  six mandatory checks in the TODO verification list satisfied. Run accepted and
  released for HITL presentation. The commit remains the Authority's act and has
  not been made.
- **Open items for the Authority:** commit authorization; page-text extraction is
  a standing seat-capability gap and will bite TODO 02's temporal rows; the shared
  geography registry must exist before two Coordinators are spawned.
- **Rule proposals (not applied):** (1) add a read-only text-extraction command to
  the Coordinator allowlist, or make Hypervisor extraction a declared step;
  (2) fix the engine's index template sentence that names its own example corpus
  path; (3) give children their own session ID in context so lineage does not
  depend on the parent transcribing it.
