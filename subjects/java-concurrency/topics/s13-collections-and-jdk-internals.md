---
subject: java-concurrency
phase: 1
order: 16
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S13 · Collections and JDK internals
> Collections and JDK internals: `HashMap`/CHM inside, object layout, boxing, primitive collections

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 16); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** answer "how does it work inside?" for every collection you use, and pick by cost, not habit. Added 27 Oct: the trading offers ask for "the Java standard library, breadth **and internals**" and "the Java Collections framework" by name.
**Lesson:** L11 (`subjects/java-concurrency/lessons.md` § L11).
**Tool:** JOL (object layout and footprint), JMH.
**Concepts:** `ArrayList` growth and `System.arraycopy`; `HashMap` inside (power-of-two table, hash spreading, load factor, resize, treeification); the `equals`/`hashCode`/`compareTo` contracts; `LinkedHashMap` access order (LRU); `TreeMap` as a red-black tree and `NavigableMap` (`floorKey`, `ceilingEntry`: an order book's price levels); `PriorityQueue` as a binary heap; `ArrayDeque` vs `LinkedList`; `ConcurrentHashMap` inside (CAS into an empty bin, a lock on the bin's first node, cooperative resize, `CounterCell`s); object headers and boxing (and JDK 25's compact object headers, JEP 519); primitive collections (fastutil, Agrona, Eclipse Collections); why Big-O hides cache misses.
**Gotchas:** a mutable key; `hashCode` without `equals`; a comparator inconsistent with `equals`; `Integer ==`; `LinkedList` as a "fast" queue; `Map<Long, X>` on a hot path; `Arrays.asList` is fixed-size; `ConcurrentModificationException` in a single thread.
**Exit check:**
1. Walk through `HashMap.put` from `hashCode()` to a tree bin. Why a power-of-two table and `h ^ (h >>> 16)`?
2. How does `ConcurrentHashMap` put without locking the whole map, and how is `size()` cheap?
3. Why is an `ArrayList<Long>` several times bigger than a `long[]`, and why does that hurt **latency**, not only memory?
4. An LRU cache from the JDK in 5 lines. What changes if it has to be thread-safe?
5. Order book price levels: `TreeMap`, a sorted array, or a fixed price ladder? Defend one with your J13.7 numbers.

## Weak spots

## Wins

## Notes

## Labs
