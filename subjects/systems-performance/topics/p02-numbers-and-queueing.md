---
subject: systems-performance
phase: 1
order: 5
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# P2 · Numbers and queueing
> Numbers and queueing: latency numbers, napkin maths, Little's law, utilization vs latency, percentiles, fan-out, USL

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 5); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** estimate first, measure second. Understand why latency explodes.
**Concepts:** latency numbers, napkin maths, Little's law, utilization and response time (M/M/1), variance (Kingman), percentiles and why you can't average them, tail latency and fan-out, Amdahl and USL, capacity planning with headroom.
**Exit check:**
1. At 90% utilization, roughly how much longer does a request wait than at 50%? Why?
2. Little's law applied to a thread pool and to a connection pool.
3. Why is averaging p99s across servers wrong, and what do you do instead?
4. 100 parallel backend calls, each with a 1% chance of being slow: what fraction of user requests are slow?
5. Walk through your capacity plan (P2.C) and defend each number.

## Weak spots

## Wins

## Notes

## Labs
