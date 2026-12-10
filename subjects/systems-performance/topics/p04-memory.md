---
subject: systems-performance
phase: 2
order: 20
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# P4 · Memory
> Memory: virtual memory, RSS, page faults, page cache, locality, TLB, swap, OOM killer, bandwidth

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 2, slot 20); see `distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** read memory numbers without being fooled, and write code that the memory system likes.
**Concepts:** virtual memory, VSZ vs RSS, minor and major page faults, page cache (and why "free" memory is small), cache locality, the TLB and huge pages, swapping, the OOM killer, memory bandwidth, NUMA (theory only on a Mac).
**Exit check:**
1. A box shows 200 MB free out of 16 GB. Is that a problem? How do you tell?
2. Why is traversing a linked list slower than an array with the same data?
3. Minor vs major faults: which one hurts, and when does each happen?
4. What decides which process the OOM killer picks? How did Kubernetes QoS set that? (Link: Resource requirements (QoS classes).)
5. When does adding threads stop helping a memory-bound loop?

## Weak spots

## Wins

## Notes

## Labs
