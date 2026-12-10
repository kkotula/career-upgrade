---
subject: java-concurrency
phase: 1
order: 15
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S8 · Concurrent collections
> Concurrent collections and blocking queues

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 15); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** pick the right collection, and know which compound actions are still yours to make atomic.
**Market lens:** how CHM works **inside** is a classic interview question; it's covered in S13, right after this stage. 💹
**Concepts:** `ConcurrentHashMap` (`compute`, `merge`, `computeIfAbsent`, weakly consistent iterators, `size()`), `CopyOnWriteArrayList`, the `BlockingQueue` family, `ConcurrentLinkedQueue`, `ConcurrentSkipListMap`, poison pills.
**Gotchas:** `HashMap` shared between threads; `get` + `put` on a CHM (lost updates); recursive `computeIfAbsent`; trusting `size()` during writes; copy-on-write under heavy writes; one poison pill for N consumers.
**Exit check:**
1. Which CHM operations are atomic, and which sequences aren't?
2. Why does recursive `computeIfAbsent` fail?
3. Weakly consistent vs fail-fast iterators.
4. `ArrayBlockingQueue` vs `LinkedBlockingQueue` vs `SynchronousQueue`: when each?
5. How do you shut down a pipeline of queues cleanly?

## Weak spots

## Wins

## Notes

## Labs
