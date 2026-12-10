---
subject: systems-performance
phase: 3
order: 40
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# P11 · Data layer
> Data layer: query plans, indexes, N+1, pool sizing, DB locks, caching, hot keys, batching

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 3, slot 40); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** the database is the usual bottleneck. Know how to find and fix it.
**Concepts:** B-tree indexes, composite index order, `EXPLAIN ANALYZE`, N+1 queries, connection pool sizing, row locks and DB deadlocks, long transactions, caching patterns and hit-ratio maths, hot keys and partitions, batching.
**Exit check:**
1. Read a query plan out loud: what's slow and why?
2. Why does a **smaller** connection pool often give higher throughput?
3. N+1 with 1 ms network latency and 500 rows: how long? And with a join?
4. A cache with a 90% hit ratio: effective latency? And at 99%?
5. One key gets half the traffic. Three options.

## Weak spots

## Wins

## Notes

## Labs
