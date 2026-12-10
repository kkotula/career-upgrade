---
subject: java-concurrency
phase: 2
order: 25
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S11 · Diagnostics: seeing inside the JVM
> Diagnostics: dumps, JFR/JMC, async-profiler, heap dumps, GC logs

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 2, slot 25); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** diagnose a misbehaving concurrent program using only tools, no guessing.
**Market lens:** "support production issues… measured in microseconds". Add jHiccup and JFR in continuous mode to your toolbox: production profiling must be cheap enough to leave on. 💹📡
**Lesson:** L9 (`subjects/java-concurrency/lessons.md` § L9).
**Tools:** thread dumps, `jcmd`, JFR + JMC, async-profiler (cpu, alloc, lock, wall), heap dumps + Eclipse MAT, GC logs (`-Xlog:gc*`), JOL.
**Concepts:** reading dumps (deadlock, lock convoy, pool starvation), contention profiles, flame graphs, safepoints and safepoint bias, heap histogram, dominator tree, GC roots, STW pauses, TLABs, escape analysis.
**Exit check:**
1. Three thread-dump patterns and what each means.
2. Why do safepoint-biased profilers lie, and how does async-profiler avoid it?
3. From a heap dump: how do you find who keeps an object alive?
4. Why does a GC pause show up as latency in every thread?
5. Walk through your incident capstone: symptom → evidence → cause → fix → verification.

## Weak spots

## Wins

## Notes

## Labs
