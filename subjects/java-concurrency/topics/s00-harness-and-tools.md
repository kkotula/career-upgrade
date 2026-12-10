---
subject: java-concurrency
phase: 1
order: 1
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S0 · Harness and tools
> Harness: JDK, single-file runs, jcstress + JMH projects, `Repeat` helper

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 1); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** run any drill in under a minute: a single file, a jcstress test or a JMH benchmark.
- JDK **25 (LTS)** or newer via SDKMAN (`sdk install java 25-tem`). Check `java -version`.
- Single-file programs: `java Drill.java` (no `javac`, no build tool). Most drills use this.
- Two small Maven projects from archetypes: **jcstress** (concurrency tests) and **JMH** (benchmarks). Kept in a separate repo, not in this repo (see `subjects/java-concurrency/roadmap.md` § Open questions).
- `Repeat` helper: runs a racy snippet N times and counts each distinct outcome.
- First look at a running JVM: `jps -l`, `jcmd <pid> help`, `jcmd <pid> Thread.print`.

## Weak spots

## Wins

## Notes

## Labs
