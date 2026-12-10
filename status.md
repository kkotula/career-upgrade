# Status

> Current focus, deadlines, next steps and parking lot. One page. Updated 2026-12-09.

## Current focus
- **AI engineering with Claude** (`subjects/ai-engineering/`), from Thu 2026-12-10.
  Five Claude certifications, all Wednesdays 08:00 Warsaw (check-in 07:30):
  - 2027-01-27 Associate (CCAO-F)
  - 2027-04-21 Developer – Foundations (CCDV-F)
  - 2027-05-26 Architect – Foundations (CCAR-F)
  - 2027-08-18 Developer – Professional (CCDV-P)
  - 2027-09-22 Architect – Professional (CCAR-P)
  Phase 1 (to 27 Jan): Associate + Python from zero in parallel.
- **DSA / NeetCode** (`subjects/dsa/`), from scratch, opened 2026-12-10 for the 2027 job
  change. December: Block B, Python first, Java on the re-solve (decided 2026-12-10).
- **CKAD:** exam taken 2026-12-09 (all questions but one attempted); result email due by 2026-12-10 evening. State stays in the Obsidian vault as an archive.

## Next
- AI-engineering: baseline frozen 2026-12-09; first session Thu 2026-12-10 (see `plans/2026-W50.md`).
- v1: `cu build` (`views/today.md`, subject pages with Mermaid roadmaps) and
  `cu today` (global queue).
- v2: `views/dashboard.html`.
- Subject reviews before opening (all migrated 2026-12-10 from the vault, status `paused`,
  drills as drafts): `java-concurrency` (must-have), `distributed-systems` (system design for
  staff interviews), `systems-performance`. First review: end of January.
  Agreed 2026-12-10: open `distributed-systems` (system design) before `java-concurrency`,
  pending both reviews.
- Job: not searching yet (2026-12-10), but wants to be interview-ready if a sensible offer
  comes along: keep DSA going and open system design early. End-of-January review: revisit,
  and decide whether the Apr/May Claude exams stay.

## Later
- Networking plumbing: name-based virtual hosting (Host header, reverse proxies, SNI) and how
  traffic flows across the Internet end to end (asked 2026-11-19). LikeC4 for architecture docs.
- Kubernetes on the side: paused (2026-12-10), revisit at the mid-January review. Focus when it
  returns: containerization underneath, controllers and operators. Not a priority.
- OS/Linux fundamentals (incl. how processes handle I/O, asked 2026-12-04).
- Go + Kubernetes/GPU infrastructure; the JVM-diagnostics operator project idea.
- Notes-reviewer agent and show-diff-before-commit skill for this repo (now a candidate
  for the AI-engineering Project 1).

## Parking lot
Ideas that came up mid-session. Processed at each weekly review: drop, schedule or keep.
- (empty)

## Log
- 2026-12-04: repo created; skeleton, conventions and templates set up.
- 2026-12-09: learning system designed (Claude Doc linked in AGENTS.md). v0
  built: `cu` CLI, schema, subject/roadmap/topic/drill templates; monthly drill
  logs replaced by `data/log.jsonl`; AGENTS.md rewritten with working
  preferences moved over from the vault.
- 2026-12-09 (later): Claude certification exams moved to Jan–Sep 2027 (5 in 9 weeks
  from zero was not realistic). AI-engineering subject drafted from the five official
  exam guides (now in `reference/exam-guides/`); Python joins Phase 1. Working system
  from the vault (daily cap, minimum version, weekly review, parking lot, gate) added
  to AGENTS.md; `plans/` added.
- 2026-12-09 (evening): AI-engineering baseline frozen (42 topics), topic files created; start moved to Thu 2026-12-10 (Krzysztof); Python track planned (8 modules + `cu stats` capstone).
- 2026-12-09/10: Python module 1a done early (uv, project layout, entry point); repo `.gitignore` got Python entries; drill aie-001 (greeter CLI) started, output not yet matching, to finish in the next chat. CKAD exam taken, result pending.
- 2026-12-10: Obsidian vault migrated (non-CKAD): java-concurrency (20 stages, 175 drills, 14 lessons), systems-performance (14, 112, 13 lessons), distributed-systems (13, 69, design rubric, combined order) as paused subjects with frozen 2026-10-27 baselines and draft drills; market requirements to `reference/`. DSA subject created from scratch (NeetCode roadmap, 19 topics); no external trackers (repo is the only source of truth). `cu`: draft drills, paused subjects skipped by `pick`.
- 2026-12-10: decided: NeetCode in Python first, Java on the re-solve; not job-hunting yet but interview-ready is the aim; Kubernetes side sessions paused until a mid-January revisit (containerization, controllers/operators).
