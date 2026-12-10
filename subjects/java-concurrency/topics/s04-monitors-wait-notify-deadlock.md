---
subject: java-concurrency
phase: 1
order: 9
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S4 · Monitors, wait/notify, deadlock
> Monitors: `synchronized`, `wait`/`notify`, deadlock and how to detect it

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 9); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** build coordination from the raw primitives, then break it.
**Lesson:** L5 (`subjects/java-concurrency/lessons.md` § L5).
**Concepts:** reentrancy, intrinsic locks, guarded blocks, `wait`/`notify`/`notifyAll`, condition predicates, deadlock, lock ordering, open calls, livelock, starvation.
**Gotchas:** `if` instead of `while` around `wait()`; `notify()` waking the wrong thread (lost wakeup); `wait()` without holding the lock; `sleep()` inside `synchronized` (keeps the lock); calling an unknown callback while holding a lock; lock ordering by `hashCode()`.
**Exit check:**
1. Why must `wait()` always be in a `while` loop? Give both reasons.
2. When is `notify()` safe instead of `notifyAll()`?
3. The four conditions for deadlock. Which one does lock ordering break?
4. Read a deadlock out of a thread dump: who holds what, who waits for what.
5. What's an open call and why does it prevent deadlocks?

## Weak spots

## Wins

## Notes

## Labs
