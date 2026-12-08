[![Livive](docs/assets/livive-banner.png)](https://www.livive.net/)

# Supervised Corpus Synthesis (`cm-livive-net`)

An experiment in **top-down multi-agent corpus generation** for RAG testing. A single Hypervisor supervises Primary Coordinators, each owning one fictional scenario, instantiating bounded Authors and independent Reviewers to build document corpora.

## Quickstart

```sh
uv sync --frozen
uv run pytest -v
```

Verify a sealed release:

```sh
uv run python scripts/release_seal.py verify releases/cafe-marte-v1/manifest.json
```

## Structure

- `AGENTS.md` — binding rules for all agents
- `config/default.toml` — default project and sealing settings
- `docs/architecture.md` — topology, protocol, release sealing, and status
- `docs/hypervisor-protocol.md` — state machine, envelopes, gates, failure modes
- `docs/scenario-isolation.md` — one-scenario-per-coordinator and concurrency rules
- `scripts/` — `render_scenario.py`, `extract_pdf_text.py`, `release_seal.py`
- `scenarios/` — per-scenario workspaces (`cafe-marte`, `aurelia-public-library`, `aurelia-city-hall`)
- `releases/` — sealed corpus manifests (`cafe-marte-v1`, `aurelia-civic-v1`)
- `rag-data-synthesizer/` — read-only authoring and rendering engine (git submodule)

-----

[![Mapped by AI-Atlas](https://getaiatlas.com/api/badge/jpeckenpaugh/cm-livive-net)](https://getaiatlas.com/projects/jpeckenpaugh/cm-livive-net)
