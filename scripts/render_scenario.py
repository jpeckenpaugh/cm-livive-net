#!/usr/bin/env python3
"""Render a scenario corpus with the engine anchored at this repository root.

The upstream renderer derives its permitted output root from its own location,
which points inside the read-only engine submodule. Scenarios live outside the
engine, so this wrapper loads the engine module and re-anchors that root at the
repository root before delegating to the engine's own CLI. It does not modify
the engine or the scenario sources.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path


def _load_engine(repo_root: Path):
    engine_path = repo_root / "rag-data-synthesizer" / "scripts" / "render_pdfs.py"
    if not engine_path.is_file():
        raise SystemExit("engine renderer not found: {}".format(engine_path))
    spec = importlib.util.spec_from_file_location("cafe_scenario_render_pdfs", engine_path)
    if spec is None or spec.loader is None:
        raise SystemExit("cannot load engine renderer: {}".format(engine_path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main(argv=None) -> int:
    repo_root = Path(__file__).resolve().parents[1]
    engine = _load_engine(repo_root)
    # The engine computes its permitted root from module __file__. Point that at
    # this wrapper so the repository root, not the engine submodule, is the root.
    engine.__file__ = str(Path(__file__).resolve())
    return engine.main(sys.argv[1:] if argv is None else argv)


if __name__ == "__main__":
    raise SystemExit(main())
