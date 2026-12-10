---
subject: java-concurrency
phase: 1
order: 3
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S2 · Shared state breaks
> Shared state breaks: lost updates, check-then-act, visibility, escaping `this`

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 3); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** see each class of bug happen with your own eyes, and name it.
**Lesson:** L1 (`subjects/java-concurrency/lessons.md` § L1).
**Concepts:** race condition vs data race, read-modify-write, check-then-act, compound actions, visibility, confinement, the first look at `synchronized` and `volatile`, `this` escaping a constructor.
**Gotchas:** `count++` "looks atomic"; locking on a new object, a boxed `Integer` or a different instance; `volatile` doesn't make `++` atomic; a `println` that makes the bug disappear; check-then-act on a synchronized collection; iterating a synchronized list without holding its lock; broken double-checked locking.
**Exit check:**
1. Why does `count++` lose updates? Show it in bytecode.
2. Race condition vs data race: one example of each, and one that is both.
3. Why can `while (!stop) {}` run forever, and why does adding a `println` "fix" it?
4. Three ways to fix a lost update. Which one shares nothing?
5. What's wrong with `if (!list.contains(x)) list.add(x)` on a `synchronizedList`?

## Weak spots

## Wins

## Notes

## Labs
