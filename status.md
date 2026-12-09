# Status

> Current focus, deadlines and next steps. One page. Updated 2026-12-09.

## Current focus
- **CKAD exam on 2026-12-09.** CKAD state stays in the Obsidian vault as an
  archive; nothing migrates into this repo.
- **Learning system v0 is in place** (`tools/cu.py`, `tools/schema.md`,
  templates). No subjects yet.

## Next
- Choose the first subjects and agree their baseline roadmaps.
- v1: `cu build` (`views/today.md`, subject pages with Mermaid roadmaps) and
  `cu today` (global queue: 150 min/day default, reviews ≤ 60 min, ≤ 3 new
  drills a day).
- v2: `views/dashboard.html` (activity heatmap, progress vs baseline, pass
  rates, review-load forecast).
- Mid-January 2027: build an AI-engineering learning roadmap (multi-agent
  setups, skills, MCP servers, context engineering, verification, evals) as a
  new subject.
- Build a notes-reviewer agent and a show-diff-before-commit skill for this
  repo (practice for agents and skills).

## Later
- Java depth (concurrency, JVM internals), system design, Go.

## Log
- 2026-12-04: repo created; skeleton, conventions and templates set up.
- 2026-12-09: learning system designed (Claude Doc linked in AGENTS.md). v0
  built: `cu` CLI, schema, subject/roadmap/topic/drill templates; monthly drill
  logs replaced by `data/log.jsonl`; AGENTS.md rewritten with working
  preferences moved over from the vault.
