---
subject: ai-engineering
phase: 1
order: 9
status: learning
confidence: 2
origin: baseline
added: 2026-12-09
updated: 2026-12-09
---
# Python for Java developers
> Parallel track in Block B, ~30 min, from 2026-12-10: uv and venvs, syntax and idioms vs Java, typing, dataclasses, exceptions, async, httpx, pytest, JSON

- **Exam guide:** prerequisite for Phase 2
- **Related:** [roadmap](../roadmap.md)

## Plan (agreed 2026-12-09)
Java-contrast track in Block B, ~30 min a session, 16 sessions + capstone, from
2026-12-10, finishing around the Associate exam (2027-01-27). Goal: scripting and
small-service fluency, so Python never slows down Phase 2. Not tested by the exams
(no code in any guide's samples); it's the tool for the builds the exams assume.
Session format: how it works (Java contrast) → predictions → timed build drill → `cu log`.
Commands are given, typed by hand. Reference: the official tutorial (docs.python.org).

| # | Module | Java contrast | Drill idea |
|---|---|---|---|
| 1 | Setup and running: `uv`, REPL, scripts, `pyproject.toml`, venvs | Maven/Gradle + JDK vs uv + venv | small CLI with arguments |
| 2 | Core syntax and types: functions, default/keyword args, f-strings, `None`, truthiness | static vs dynamic typing; everything is an object | predict-the-output rounds, a text tool |
| 3 | Collections: list, dict, set, tuple; comprehensions, slicing, unpacking, `enumerate`/`zip`, sort by key | streams vs comprehensions | count and rank things in a log |
| 4 | Classes and data: classes, `@dataclass`, `__repr__`/`__eq__`, enums, duck typing, `Protocol` | records, interfaces, POJOs | model drills and attempts |
| 5 | Errors, files, JSON: exceptions, `with`, `pathlib`, `json` | unchecked-only exceptions; try-with-resources | summarise `data/log.jsonl` |
| 6 | Modules and typing: imports, `__main__`, type hints, `pydantic` | packages; Bean Validation vs pydantic | validated config/schema loader |
| 7 | Testing: `pytest`, fixtures, parametrize | JUnit 5 | tests for modules 3–6 |
| 8 | HTTP and async: `httpx`, `async`/`await`, `asyncio.gather`, keys from `.env` | HttpClient, CompletableFuture | concurrent API calls with retries |
| ★ | Capstone: read `tools/cu.py`, implement `cu stats` with tests | | a real feature in this repo |

Change 2026-12-10 (confirmed): modules 2–4 (syntax, collections, classes) are practised through
NeetCode problems in Python (`subjects/dsa/`, Block B); modules 5–8 (files/JSON, pydantic,
pytest, HTTP/async) run separately in January, one session a week, before Phase 2.

Out of scope: web frameworks (FastAPI only later, if Project 1 needs it), data science,
packaging/publishing, metaclasses, CPython internals.

## Weak spots
- 2026-12-09/10: exact output drifts (missing `!`, then the whole `Hello, …!` greeting in aie-001). Read the expected output back before calling a task done.

## Wins
- 2026-12-09: module 1a done a day early: uv + Python 3.15 installed, `uv init` packaged layout read (pyproject.toml, .python-version, uv.lock, src/ package, `__init__.py`, `[project.scripts]` entry point), script vs entry point, `.venv` explained.
- 2026-12-10: argparse parts of aie-001 right first time (positional, `store_true`, `type=int` + default).

## Notes

## Labs
- [2026-12-python-basics](../labs/2026-12-python-basics/README.md): uv project layout, entry point, `greet.py` (aie-001)
