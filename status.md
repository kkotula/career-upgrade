# Status

> Goals, current focus, deadlines, next steps and parking lot. One page. Updated 2026-12-13.

## Goals
- **Job (2027):** a staff-level backend role, technically demanding, at a stable company with
  a steady revenue stream (not a VC-dependent startup), within roughly 6–12 months. Not
  searching yet (2026-12-10), but interview-ready if a sensible offer comes along.
- **Profile:** a generalist with deep JVM expertise: high-performance and low-latency JVM
  work, systems performance and performance debugging, scalable distributed systems (trading,
  AdTech/RTB-style systems; see `reference/market-requirements.md`). Kubernetes and GPU
  infrastructure (Go) is a direction of interest, not a current track.
- **AI engineering:** the five Claude certifications in 2027, and real build/run/design skill
  with Claude.
- **Alongside:** managerial and soft skills, not only technical ones.
- **Direction (Krzysztof, 2026-12-13):** be an engineer who works on hard, real engineering
  problems (high-scale, high-performance: JVM performance, distributed systems), not basic CRUD.
  That is harder to replace by AI and is the work he finds meaningful. AI fluency is the
  multiplier on top: all five Claude certifications stay, because more and more employers want
  AI skills and, between similar Java candidates, the AI-certified one stands out. After the
  Associate exam the main road is DSA and system design. `distributed-systems` opens early by
  Krzysztof's decision (2026-12-13), not at the end-of-January review: roadmap review on Tue
  2026-12-15, then `status: active` once its first stage's drafts are polished.
- **How:** consistency over intensity (the working system in `AGENTS.md`).

## Current focus
- **AI engineering with Claude** (`subjects/ai-engineering/`), from Thu 2026-12-10.
  Five Claude certifications. Associate moved earlier and booked (2026-12-13); the other four
  stay on Wednesdays 08:00 Warsaw (check-in 07:30):
  - **2026-12-18 (Fri) 07:00 Associate (CCAO-F)**, booked; was 2027-01-27
  - 2027-04-21 Developer – Foundations (CCDV-F)
  - 2027-05-26 Architect – Foundations (CCAR-F)
  - 2027-08-18 Developer – Professional (CCDV-P)
  - 2027-09-22 Architect – Professional (CCAR-P)
  Exam week W51 (`plans/2026-W51.md`), kept light: mornings DSA in Python, evenings about an
  hour of Associate exam prep (reading + mocks).
  After the exam: Python in Block B through DSA, and decide what Phase 2 (CCDV-F) starts with.
- **DSA / NeetCode** (`subjects/dsa/`), from scratch, opened 2026-12-10 by Krzysztof's
  decision (job change). Block B: Python first, Java on the re-solve.
- **CKAD:** exam taken 2026-12-09; result email due by the evening of 2026-12-10. Not tracked
  in this repo.

## Next
- Paused subjects, imported 2026-12-10 with drills as drafts, each to be reviewed before it
  opens: `distributed-systems` (system design, the bigger gap for staff interviews),
  `java-concurrency` (must-have), `systems-performance`. Reviews at the end of January;
  `distributed-systems` opens before `java-concurrency` (agreed 2026-12-10).
- End-of-January review: revisit the job timing and decide whether the April/May Claude
  exams stay where they are.
- Python modules 5–8 (files/JSON, pydantic, pytest, HTTP/async) in January, one session a
  week, before AI-engineering Phase 2 (`subjects/ai-engineering/topics/python-for-java-devs.md`).
- `cu` v1: `cu build` (`views/today.md`, subject pages with Mermaid roadmaps) and `cu today`
  (global queue); v2: `views/dashboard.html`.

## Later
- Kubernetes on the side: paused (2026-12-10), revisit at the mid-January review. Focus when it
  returns: containerization underneath, controllers and operators. Not a priority.
- Networking plumbing: name-based virtual hosting (Host header, reverse proxies, SNI) and how
  traffic flows across the Internet end to end (asked 2026-11-19). LikeC4 for architecture docs.
- OS/Linux fundamentals (incl. how processes handle I/O, asked 2026-12-04).
- Go + Kubernetes/GPU infrastructure; project ideas in `reference/project-ideas.md`.
- Notes-reviewer agent and show-diff-before-commit skill for this repo (a candidate for the
  AI-engineering Project 1).

## Parking lot
Ideas that came up mid-session. Processed at each weekly review: drop, schedule or keep.
- (empty)

## Log
- 2026-12-04: repo created; skeleton, conventions and templates set up.
- 2026-12-09: learning system designed (Claude Doc linked in `AGENTS.md`). v0 built: `cu`
  CLI, schema, subject/roadmap/topic/drill templates; drill attempts move to
  `data/log.jsonl`; `AGENTS.md` rewritten with Krzysztof's working preferences.
- 2026-12-09 (later): Claude certification exams moved to Jan–Sep 2027 (5 in 9 weeks from
  zero was not realistic). AI-engineering subject drafted from the five official exam guides
  (`reference/exam-guides/`); Python joins Phase 1. The working system from the CKAD months
  (daily cap, minimum version, weekly review, parking lot, gate) added to `AGENTS.md`;
  `plans/` added.
- 2026-12-09 (evening): AI-engineering baseline frozen (42 topics), topic files created; start
  moved to Thu 2026-12-10 (Krzysztof); Python track planned (8 modules + `cu stats` capstone).
- 2026-12-09/10: Python module 1a done early (uv, project layout, entry point); `.gitignore`
  got Python entries; drill aie-001 (greeter CLI) done and logged `hard`. CKAD exam taken,
  result pending.
- 2026-12-10: the Oct 2026 plans imported as paused subjects with frozen 2026-10-27 baselines
  and draft drills: `java-concurrency` (20 stages, 175 drills, 14 lessons),
  `systems-performance` (14, 112, 13 lessons), `distributed-systems` (13, 69, design rubric,
  three-track combined order); market requirements to `reference/`. DSA subject created from
  scratch (NeetCode roadmap, 19 topics). The repo is the only source of truth (no external
  trackers). `cu`: draft drills, paused subjects skipped by `pick`.
- 2026-12-10: decided: NeetCode in Python first, Java on the re-solve; not job-hunting yet but
  interview-ready; Kubernetes side sessions paused until a mid-January revisit
  (containerization, controllers/operators).
- 2026-12-10: setup review: links in the imported subjects point to repo paths; `AGENTS.md`
  gained the week plan at session start, autonomy, scope-creep rule, gate update, link and
  commit conventions; `tools/schema.md` gained the topic lifecycle; Goals added here;
  `cu log` refuses draft and retired drills; DSA lab home; project ideas kept in `reference/`.
- 2026-12-13: Associate readiness, all in claude.ai: mock Form A (Claude-written, 40 items) 93%;
  CertSafari timed mock 42/50 (84%; D1 6/8, D2 10/10, D3 7/8, D4 7/9, D5 6/6, D6 6/9 = only
  domain under 70%). Krzysztof decided he is ready and booked the Associate exam for Fri
  2026-12-18 07:00 Warsaw (was 2027-01-27). W51 plan rewritten as a light exam week: DSA mornings,
  ~1 h exam prep evenings (governance first, unseen Form B on Tue, nothing new on Thu).
- 2026-12-13 (evening): career direction recorded under Goals: hard engineering problems as the
  core, AI fluency as the multiplier, all five Claude certifications kept; DSA and system design
  are the main road after the Associate exam.
- 2026-12-13 (late): Krzysztof decided to open `distributed-systems` (system design) early,
  starting with its roadmap review on Tue 2026-12-15 morning; lab work waits until after the exam.
