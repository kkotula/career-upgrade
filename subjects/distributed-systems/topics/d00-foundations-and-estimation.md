---
subject: distributed-systems
phase: 1
order: 6
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# D0 · Foundations and estimation
> Foundations: partial failure, system models, estimation, availability maths

- **Related:** [roadmap](../roadmap.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 6); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** think in partial failures and numbers from day one.
**Concepts:** what makes a system distributed (partial failure, no global clock, unreliable network); the fallacies of distributed computing; system models: crash-stop vs crash-recovery vs Byzantine, synchronous vs asynchronous vs partially synchronous; the two generals problem; safety vs liveness; availability maths (nines, components in series and in parallel); estimation (QPS, storage, bandwidth, number of machines), building on P2 (`subjects/systems-performance/topics/p02-numbers-and-queueing.md`).
**Lab:** set up Maelstrom, write a small Java node library (read JSON from stdin, reply on stdout, message ids), pass Glomers *echo*.
**Exit check:**
1. A request to another node timed out. List everything that might have happened, and what you can and can't conclude.
2. Safety vs liveness: one example of each from a system you know.
3. Two services at 99.9% each, called in series. Availability? And with two replicas of each in parallel?
4. RTB House: 20M requests/s, average bid request 1 KB. Inbound bandwidth? Machines, if one does 20k req/s at 50% CPU?
5. Why does the asynchronous model make some problems impossible, and why do real systems still work?

## Weak spots

## Wins

## Notes

## Labs
