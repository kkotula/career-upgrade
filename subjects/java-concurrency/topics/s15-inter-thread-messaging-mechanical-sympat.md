---
subject: java-concurrency
phase: 2
order: 29
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S15 · Inter-thread messaging: mechanical sympathy
> Inter-thread messaging: single writer, SPSC rings, padding, wait strategies, **Disruptor**

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 2, slot 29); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** build the queues low-latency systems run on, benchmark them honestly, then use the LMAX Disruptor like its authors.
**Lesson:** L13 (`subjects/java-concurrency/lessons.md` § L13).
**Tools:** JMH, HdrHistogram, JCTools, LMAX Disruptor, async-profiler; `taskset` in the Lima VM.
**Concepts:** the single-writer principle; SPSC/MPSC/MPMC queues; ring buffers with power-of-two masks; sequences, padding, `@Contended`; publication with `setRelease`/`lazySet`; smart batching; wait strategies (blocking, sleeping, yielding, busy-spin) and their CPU vs latency cost; Disruptor: claim → write → publish, consumer dependency graphs; backpressure when the ring is full; thread affinity and core isolation; jitter sources (GC, safepoints, page faults, frequency scaling, SMT siblings, interrupts); the LMAX architecture (journal and replicate in parallel, then business logic on one thread).
**Gotchas:** two writers on an "SPSC" queue; reading data before its sequence is published; more busy-spinning threads than cores; batching that hides a slow consumer until the ring fills; padding undone by field layout; per-message `nanoTime` overhead in the benchmark.
**Exit check:**
1. Why is one writer per piece of data the fastest design? Where else have you met it (H8, Kafka partitions)?
2. How does a Disruptor producer publish, and how does a consumer know it's safe to read? Which memory-order operations do that?
3. Busy-spin vs blocking wait: the cost of each, and when each is right.
4. Your queue shootout (J15.4): explain the p99.9 differences.
5. Five sources of jitter in a JVM process and how you'd detect each.

## Weak spots

## Wins

## Notes

## Labs
