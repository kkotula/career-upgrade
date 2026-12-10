---
subject: systems-performance
phase: 2
order: 31
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# P9 · Load testing and capacity
> Load testing and capacity: open vs closed models, coordinated omission, the knee, soak tests

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 2, slot 31); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** run load tests that tell the truth, and answer "how much traffic can we take?".
**Concepts:** closed vs open workload models, coordinated omission, arrival rate vs concurrency, ramp/step/soak/spike tests, finding the knee, a saturated load generator, test environment parity, test plans.
**Exit check:**
1. Closed vs open model: which one hides latency, and why?
2. What is coordinated omission, and which tools avoid it?
3. How do you know the load generator isn't the bottleneck?
4. Show your knee graph: what saturated at the knee?
5. What does a soak test find that a 5-minute test doesn't?

## Weak spots

## Wins

## Notes

## Labs
