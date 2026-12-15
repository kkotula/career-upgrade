---
subject: ai-engineering
phase: 1
order: 9
status: learning
confidence: 2
origin: baseline
added: 2026-12-09
updated: 2026-12-15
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
- 2026-12-14/15: values drift while typing, again (simple-tool-calling): `,` for `:` in dict literals twice (built sets: `metadata`, `handler`), `python-doten`, `.schemas` lost when pasting the loop, a trailing comma on the command line. Each looked like "nothing works". Copy names from the source; read the error's last line first.
- 2026-12-14/15: Java reflexes: `parts = list[str]` (a type, not an empty list: hint after `:`, value after `=`), `import main from …` (JS order), `block.content.text` (one level too deep).

## Wins
- 2026-12-09: module 1a done a day early: uv + Python 3.15 installed, `uv init` packaged layout read (pyproject.toml, .python-version, uv.lock, src/ package, `__init__.py`, `[project.scripts]` entry point), script vs entry point, `.venv` explained.
- 2026-12-10: argparse parts of aie-001 right first time (positional, `store_true`, `type=int` + default).
- 2026-12-14/15: simple-tool-calling lab working end to end: a tool-calling agent loop against the Claude API, moved to a src-layout package (`uv run simple-tool-calling`, `python -m`), `Toolbox` `Protocol` + `@dataclass(frozen=True)` `Tool` + `FunctionToolbox`, `Conversation` with constructor injection (client, toolbox, prompt), tested with a fake client; ruff as dev dependency. Commit 87efefd.

## Notes
- 2026-12-14: building an app on day 4 (before modules 2–4) overloaded him: every line was new in two or three ways, and a full review table read as a verdict ("I'll never learn this"). What worked: one step per message, Java and Python side by side, checking each step before the next.

## Labs
- [2026-12-python-basics](../labs/2026-12-python-basics/README.md): uv project layout, entry point, `greet.py` (aie-001)
- [simple-tool-calling](../labs/simple-tool-calling/): ShopCo support agent with tool use; package layout, Protocol, dataclass, constructor injection (2026-12-14/15)
