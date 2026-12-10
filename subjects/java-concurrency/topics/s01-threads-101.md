---
subject: java-concurrency
phase: 1
order: 2
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S1 · Threads 101
> Threads 101: start/join, states, daemon, interrupt, uncaught exceptions

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 2); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** a thread's whole life, with no surprises.
**Concepts:** `Thread`, `Runnable`, `start()` vs `run()`, `join()`, `sleep()`, names, daemon vs user threads, the 6 thread states, interruption as a *request* (cooperative cancellation), uncaught exception handlers, `ThreadLocal`, the `Thread.Builder` API.
**Gotchas you'll hit on purpose:** calling `run()` instead of `start()`; starting a thread twice; the JVM not exiting because of a user thread; catching `InterruptedException` and carrying on; a thread dying silently; assuming threads run in the order they were started.
**Exit check (explain out loud):**
1. What exactly happens between `new Thread(r)` and the first line of `r` running?
2. Which thread states can a thread be in while it waits for something, and what's the difference?
3. What is an interrupt, what isn't it, and what are the two ways a thread finds out about one?
4. Why does catching `InterruptedException` without re-interrupting break callers?
5. When does the JVM exit?

## Weak spots

## Wins

## Notes

## Labs
