---
subject: java-concurrency
phase: 2
order: 28
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S14 · Allocation, GC and JIT for latency
> Allocation, GC and JIT for latency: zero-garbage hot paths, GC choice, warm-up, deopt

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 2, slot 28); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** a hot path that allocates nothing in steady state, proven; a GC choice you can defend for a latency target; no surprises from the JIT.
**Lesson:** L12 (`subjects/java-concurrency/lessons.md` § L12).
**Tools:** async-profiler (`-e alloc`), JMH `-prof gc`, JFR allocation events, `-Xlog:gc*`, `-Xlog:safepoint`, `-XX:+PrintCompilation`, Epsilon GC, jHiccup, HdrHistogram.
**Concepts:** allocation rate drives GC frequency; TLABs; escape analysis and when it fails; reuse vs pools vs flyweights; `long` fixed-point money; hidden allocations (boxing, lambdas capturing state, iterators, varargs, string concatenation, logging); GCs for latency: G1 pause goals, generational ZGC, generational Shenandoah (final in JDK 25), Epsilon as a "zero garbage" proof; safepoints and time-to-safepoint; the JIT: tiers, OSR, inlining, deoptimization, megamorphic calls; warm-up and JDK 24–25's AOT cache (JEP 483, 514, 515); `AlwaysPreTouch`, large pages.
**Gotchas:** a "garbage-free" path that allocates in the logger; boxing in generics; streams and `Optional` on the hot path; slow first calls; a deopt storm after a rare branch; `currentTimeMillis` for latency.
**Exit check:**
1. Show the hot path's allocation rate before and after, and prove "zero" with Epsilon.
2. Why does allocation rate, not heap size, decide how often GC runs? What does a TLAB buy you?
3. When does escape analysis fail to remove an allocation?
4. G1, ZGC or Shenandoah for p99.9 < 1 ms? Pick, defend, and say what your pick costs.
5. What is deoptimization, how do you see it, and why do trading systems warm up before the market opens?

## Weak spots

## Wins

## Notes

## Labs
