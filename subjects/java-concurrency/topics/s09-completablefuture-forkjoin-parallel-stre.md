---
subject: java-concurrency
phase: 2
order: 21
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S9 · CompletableFuture, ForkJoin, parallel streams
> `CompletableFuture`, ForkJoin, parallel streams

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 2, slot 21); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** compose async work with correct threading, errors and timeouts.
**Lesson:** L8 (`subjects/java-concurrency/lessons.md` § L8), first half (work stealing).
**Tool:** async-profiler in `wall` mode (where threads spend time, including waiting).
**Concepts:** `supplyAsync`, `thenApply`/`thenCompose`/`thenCombine`, `*Async` variants, `exceptionally`/`handle`/`whenComplete`, `allOf`/`anyOf`, `orTimeout`/`completeOnTimeout`, the common pool, `RecursiveTask`, work stealing, parallel streams.
**Gotchas:** blocking calls on the common pool; `thenApply` running on an unexpected thread; `CompletableFuture<CompletableFuture<T>>`; an exception nobody handles (silently lost); `cancel(true)` doesn't interrupt; side effects in parallel streams; `parallel()` on small data.
**Exit check:**
1. Which thread runs `thenApply`? Which runs `thenApplyAsync`?
2. `exceptionally` vs `handle` vs `whenComplete`.
3. Why is blocking in the common pool dangerous? What's its size?
4. How does work stealing balance a `RecursiveTask`?
5. Three ways a parallel stream can give a wrong answer or be slower.

## Weak spots

## Wins

## Notes

## Labs
