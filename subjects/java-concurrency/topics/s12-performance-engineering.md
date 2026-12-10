---
subject: java-concurrency
phase: 2
order: 27
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S12 · Performance engineering
> Performance engineering: contention, scaling, latency

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 2, slot 27); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** make concurrent code faster with evidence, and know when more threads make it slower.
**Market lens:** RTB House asks for "estimating theoretical capacity to finding production bottlenecks": every benchmark here starts with an estimate written down first (P2 (`subjects/systems-performance/topics/p02-numbers-and-queueing.md`) style). 📡💹
**Lesson:** L10 (`subjects/java-concurrency/lessons.md` § L10).
**Concepts:** JMH pitfalls, Amdahl's law, Universal Scalability Law, lock striping, contention vs coherence costs, throughput vs latency, percentiles, coordinated omission, the single-writer principle.
**Exit check:**
1. Four ways a JMH benchmark lies, and the fix for each.
2. Amdahl vs USL: why can throughput **drop** with more threads?
3. Show your scaling curve for the counters and explain its shape.
4. Why is p99 more useful than the average? What is coordinated omission?
5. Defend every change in your "tune-it" capstone with a number.

## Weak spots

## Wins

## Notes

## Labs
