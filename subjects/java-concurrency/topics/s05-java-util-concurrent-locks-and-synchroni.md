---
subject: java-concurrency
phase: 1
order: 10
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S5 · `java.util.concurrent` locks and synchronizers
> `java.util.concurrent` locks and synchronizers

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 10); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** know which tool fits which coordination problem, and each tool's trap.
**Lesson:** L5, second half (AQS, `park`/`unpark`).
**Tool:** JFR. Record a run, find where threads waited (`jdk.ThreadPark`, `jdk.JavaMonitorEnter`).
**Concepts:** `ReentrantLock` (`tryLock`, timeouts, `lockInterruptibly`, fairness), `Condition`, `ReentrantReadWriteLock`, `StampedLock`, `Semaphore`, `CountDownLatch`, `CyclicBarrier`, `Phaser`.
**Gotchas:** `unlock()` not in `finally`; `lock()` inside the `try`; read → write lock upgrade (hangs); `StampedLock` isn't reentrant; `countDown()` only on the happy path; releasing a permit you never acquired; livelock with `tryLock` retries without random backoff.
**Exit check:**
1. `synchronized` vs `ReentrantLock`: what can each do that the other can't?
2. Fair vs unfair lock: what changes, and what does it cost?
3. Why does a read-write lock upgrade deadlock, and how do you do it safely?
4. Latch vs barrier vs semaphore: one real use case each.
5. In a thread dump, why does a thread waiting on a `ReentrantLock` show `WAITING (parking)` and not `BLOCKED`?

## Weak spots

## Wins

## Notes

## Labs
