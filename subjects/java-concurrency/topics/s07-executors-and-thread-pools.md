---
subject: java-concurrency
phase: 1
order: 14
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S7 · Executors and thread pools
> Executors and thread pools

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 14); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** run work on pools without leaks, silent failures or deadlocks.
**Market lens:** RTB-style services are pools behind a hard deadline. Size pools with Little's law and reject early instead of queueing past the deadline (pairs with P10 (`subjects/systems-performance/topics/p10-overload-and-resilience.md`)). 📡
**Lesson:** L7 (`subjects/java-concurrency/lessons.md` § L7).
**Concepts:** `ExecutorService`, `ThreadPoolExecutor` parameters and its growth rule, rejection policies, `ScheduledExecutorService`, `Future`, cancellation, `shutdown` vs `shutdownNow`, thread factories, pool sizing, backpressure, `ThreadLocal` in pools.
**Gotchas:** forgetting `shutdown()` (JVM never exits); exceptions vanishing inside `submit()`; a scheduled task that throws once and never runs again; `max` threads never created because the queue is unbounded; a task waiting on another task in the same small pool (thread-starvation deadlock); `ThreadLocal` values leaking between requests; unbounded queue → OOM.
**Exit check:**
1. In what order does a `ThreadPoolExecutor` use core threads, the queue and max threads?
2. `submit()` vs `execute()`: where does an exception go?
3. How do you size a pool for CPU-bound vs IO-bound work? Use Little's law.
4. Explain thread-starvation deadlock and two fixes.
5. Write the shutdown idiom from memory and explain each line.

## Weak spots

## Wins

## Notes

## Labs
