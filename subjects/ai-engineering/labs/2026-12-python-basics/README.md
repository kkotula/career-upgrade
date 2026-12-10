# Python basics
> Python for a Java developer: the uv project layout, scripts vs entry points, and small CLI drills.

- **Date:** 2026-12-09
- **Subject / topic:** `ai-engineering` / `python-for-java-devs`
- **Versions:** Python 3.15 via `uv` (`.python-version`, `uv.lock`)

## Run
```bash
uv run hello.py                    # a plain script
uv run 2026-12-python-basics       # the package entry point ([project.scripts])
uv run greet.py Krzysztof --shout --times 2   # drill aie-001
```

## What it shows
- `uv init` packaged layout: `pyproject.toml`, `src/_2026_12_python_basics/__init__.py`,
  `.venv/` (ignored by git), `uv.lock` (committed).
- `greet.py`: argparse with a positional argument, a flag and a typed option (drill `aie-001`).

## Outcome
Module 1 done 2026-12-09/10; `aie-001` logged `hard` (exact output drifted twice).
