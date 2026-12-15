<p align="center">
  <a href="https://www.livive.net/">
    <img src="docs/assets/livive-banner.png" alt="Livive — interactive portfolio of games, AI/ML, vision, language, and dev tools" width="100%">
  </a>
</p>

# cm-livive-net

A supervised multi-agent experiment that synthesizes fictional document corpora
for RAG testing — one Hypervisor, scenario-owning Coordinators, bounded Authors,
and independent Reviewers, with every release sealed by a nested Merkle manifest.

[![CI](https://github.com/jpeckenpaugh/cm-livive-net/actions/workflows/ci.yml/badge.svg)](https://github.com/jpeckenpaugh/cm-livive-net/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](#license)

**▶ [Explore the project page](https://www.livive.net/p/cm-livive-net/)** — topology,
protocol, and sealed releases for Cafe Marte and the Aurelia Commons scenarios.

<p align="center">
  <a href="https://www.livive.net/p/cm-livive-net/">
    <img src="docs/assets/cm-livive-net-project.png" alt="Livive project page for Supervised Corpus Synthesis (cm-livive-net)" width="100%">
  </a>
</p>
<p align="center"><sub>Livive project page · <a href="https://www.livive.net/#project=cm-livive-net">Open interactive view</a> · <a href="https://www.livive.net/p/cm-livive-net/">Project details</a></sub></p>

## What it is

- **Supervised, not swarm.** A Hypervisor frames scope and verifies evidence; one
  Coordinator owns each scenario; Authors write only assigned Markdown; Reviewers
  are read-only. No sibling communication exists.
- **Fiction by construction.** Three scenarios — Cafe Marte on Mars, plus the
  Aurelia Library and City Hall — use invented entities, currency, geography, and
  calendars so models answer from the corpus, not pretrained memory.
- **Protocol-enforced.** Every assignment runs ASSIGN → INTERROGATE → ADJUDICATE
  → EXECUTE → VERIFY → ACCEPT, with fact-ledger provenance and no external
  grounding below the Hypervisor.
- **Auditable output.** 34 Markdown sources and 34 rendered PDFs (143 pages)
  across three corpora, each with a document index, a golden query-by-capability
  matrix, and isolation reports.
- **Sealed releases.** `cafe-marte-v1` (42 files) and `aurelia-civic-v1` (98
  files) verify with one command; CI runs the seal checks on every push.

## Quick start

Python 3.14 is pinned in `.python-version`; `uv` installs it automatically.

```sh
uv sync --frozen
uv run pytest -v
```

Verify the sealed releases:

```sh
uv run python scripts/release_seal.py verify releases/cafe-marte-v1/manifest.json
uv run python scripts/release_seal.py verify releases/aurelia-civic-v1/manifest.json
```

Run the deterministic lexical retrieval baseline over the unsealed question
fixture (synthetic corpora; lexical only, not model or semantic quality):

```sh
uv run python scripts/retrieval_baseline.py --questions evaluation/questions.json --k 1 3 5
```

## Documentation

| Doc | Contents |
| --- | --- |
| [Architecture](docs/architecture.md) | topology, run output, release sealing, current status |
| [Hypervisor protocol](docs/hypervisor-protocol.md) | state machine, envelopes, gates, escalation, failure modes |
| [Scenario isolation](docs/scenario-isolation.md) | workspace ownership, namespacing, concurrency contract |
| [Aurelia Commons](docs/aurelia-commons.md) | HITL-owned shared geography registry |
| [Release trace](docs/release-trace.md) | pinned engine revision, end-to-end scenario trace, seal verification |
| [Retrieval baseline](evaluation/README.md) | unsealed question fixture, lexical Recall@k and control behavior |
| [Agent rules](AGENTS.md) | binding role, phase, scope, and boundary rules |

## Project layout

```
AGENTS.md              binding rules loaded by every agent
config/                default scenario and sealing settings
docs/                  architecture, protocol, isolation, geography, assets
scenarios/             cafe-marte, aurelia-library, aurelia-city-hall
releases/              sealed manifests and human-readable SEAL.txt stamps
evaluation/            unsealed retrieval-baseline fixture and report
reports/               Hypervisor verification and HITL packs
scripts/               render wrapper, PDF text extractor, Merkle sealer,
                       deterministic retrieval baseline
tests/                 config, release-seal (including tamper), and baseline tests
docker/                reproducible verify image
rag-data-synthesizer/  read-only authoring engine (git submodule)
.opencode/             Hypervisor, Coordinator, Author, Reviewer seat profiles
.github/               CI workflow
```

## License

MIT © 2026 Jarad Peckenpaugh. See [LICENSE](LICENSE).

-----

[![Mapped by AI-Atlas](https://getaiatlas.com/api/badge/jpeckenpaugh/cm-livive-net)](https://getaiatlas.com/projects/jpeckenpaugh/cm-livive-net)
