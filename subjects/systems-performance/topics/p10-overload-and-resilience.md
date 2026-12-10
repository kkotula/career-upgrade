---
subject: systems-performance
phase: 3
order: 39
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# P10 · Overload and resilience
> Overload and resilience: timeouts, retries + jitter, retry storms, circuit breakers, load shedding, metastable failures

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 3, slot 39); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** systems that degrade instead of collapsing.
**Concepts:** timeouts and deadline propagation, retries with exponential backoff and jitter, retry budgets, retry storms, the thundering herd, circuit breakers, bulkheads, load shedding and admission control, goodput, hedged requests, metastable failures, cache stampedes.
**Exit check:**
1. Three layers each retry 3 times: what happens at the bottom when it slows down?
2. Why add jitter? Draw the load with and without it.
3. Why does an overloaded service without load shedding serve **fewer** good requests than its capacity?
4. What is a metastable failure, and why doesn't removing the trigger end it?
5. Hedged requests: what do they cost, and when are they worth it?

## Weak spots

## Wins

## Notes

## Labs
