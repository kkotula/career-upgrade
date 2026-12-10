---
subject: java-concurrency
phase: 2
order: 22
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S10 · Virtual threads and structured concurrency
> Virtual threads, scoped values, structured concurrency

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 2, slot 22); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** know when virtual threads help, when they don't, and how to debug them.
**Market lens:** great for I/O fan-out (a bidder calling caches and services), wrong for a µs hot path (trading uses a few pinned platform threads). Be able to say which and why. 📡💹
**Lesson:** L8, second half (continuations, carrier threads, pinning).
**Tool:** `jcmd <pid> Thread.dump_to_file -format=json`, JFR `jdk.VirtualThreadPinned`.
**Concepts:** virtual threads, carrier threads, mounting, pinning (and what JDK 24 changed for `synchronized`), limiting concurrency with semaphores, `ScopedValue`, `StructuredTaskScope` (still a preview API, check your JDK's javadoc).
**Gotchas:** pooling virtual threads; expecting a speedup on CPU-bound work; heavy `ThreadLocal`s × a million threads; pinning on native frames; an unbounded fan-out that floods a downstream service.
**Exit check:**
1. What happens to a virtual thread at a blocking call?
2. What is pinning, and what still pins after JDK 24?
3. Why don't you pool virtual threads, and how do you limit concurrency instead?
4. `ThreadLocal` vs `ScopedValue`.
5. What problem does structured concurrency solve that `CompletableFuture` doesn't?

## Weak spots

## Wins

## Notes

## Labs
