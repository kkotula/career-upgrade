---
subject: java-concurrency
phase: 1
order: 7
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S3 · Hardware and the Java Memory Model
> Hardware and JMM: caches, store buffers, reordering, happens-before, safe publication

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 7); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** the theory block. Replace "flush to main memory" with happens-before, backed by experiments on your own CPU.
**Market lens:** trading servers are x86 Linux; your Mac is ARM. Interviewers expect you to know which reorderings x86 still allows (store→load, J3.3) and why `volatile` writes cost more there. 💹
**Lessons:** L2 (`subjects/java-concurrency/lessons.md` § L2) (caches, store buffers, barriers), L3 (`subjects/java-concurrency/lessons.md` § L3) (happens-before), L4 (`subjects/java-concurrency/lessons.md` § L4) (safe publication).
**Tool:** jcstress. It runs tiny tests millions of times and lists every outcome it saw, with counts.
**Concepts:** cache lines, MESI, store buffers, memory barriers, x86-TSO vs ARM, program order, synchronization order, happens-before rules, data race (JLS definition), DRF-SC, `final` field semantics, safe publication idioms, class initialization.
**Gotchas:** writer synchronized but reader not; `volatile` on the wrong field; partially constructed objects; `long`/`double` tearing (allowed by the spec); assuming the order you see on x86 holds on ARM.
**Exit check:**
1. Explain happens-before in 2 minutes **without** the words "flush" or "main memory".
2. Message passing: why does `volatile` on `ready` fix it, but `volatile` on `data` doesn't?
3. Store buffering (Dekker): why can both threads read 0, even on x86?
4. List the happens-before rules you use most, including 3 from `java.util.concurrent`.
5. Four ways to publish an object safely. Why are immutable objects safe even when published through a race?

## Weak spots

## Wins

## Notes

## Labs
