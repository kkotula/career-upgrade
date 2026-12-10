---
subject: java-concurrency
phase: 1
order: 11
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S6 · Atomics, CAS, lock-free
> Atomics, CAS, lock-free, false sharing, `VarHandle`

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 11); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** understand what's under every lock-free structure, and measure it.
**Market lens:** this is the foundation of the Disruptor (S15): sequences are padded `long`s published with release semantics. Treat false sharing and `setRelease`/`getAcquire` as **must know**, not optional. 💹📡
**Lesson:** L6 (`subjects/java-concurrency/lessons.md` § L6).
**Tool:** JMH (first benchmarks), JOL (field layout).
**Concepts:** CAS loops, `AtomicInteger`/`Long`/`Reference`, `updateAndGet` re-running, `LongAdder` striping, ABA and `AtomicStampedReference`, a Treiber stack, false sharing and `@Contended`, `VarHandle` access modes (plain, opaque, acquire/release, volatile), spin locks, `Thread.onSpinWait()`.
**Gotchas:** side effects inside `updateAndGet`; check-then-act across two atomics; `AtomicLong` as a hot counter under contention; two hot fields in the same cache line; acquire/release where a full fence is needed.
**Exit check:**
1. What does CAS do in hardware, and why is it not free under contention?
2. Why can the function in `updateAndGet` run more than once?
3. Explain ABA with a concrete interleaving. Why does Java's GC mostly protect you?
4. Why is `LongAdder` faster than `AtomicLong` under contention, and when is it the wrong choice?
5. What's false sharing, how did you measure it, and how do you fix it?

## Weak spots

## Wins

## Notes

## Labs
