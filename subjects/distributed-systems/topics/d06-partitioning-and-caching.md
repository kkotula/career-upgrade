---
subject: distributed-systems
phase: 3
order: 34
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# D6 · Partitioning and caching
> Partitioning and caching: consistent hashing, rebalancing, hot keys, cache patterns, Aerospike/Memcached

- **Related:** [roadmap](../roadmap.md)
- **Phase/order:** from the three-track combined order (phase 3, slot 34); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** spread data and load, and survive the key that gets half the traffic.
**Concepts:** key-range vs hash partitioning; consistent hashing, virtual nodes, rendezvous hashing; rebalancing; request routing; local vs global secondary indexes; hot keys and skew (splitting, salting, replicas for reads); cache patterns (cache-aside, read/write-through, write-behind); invalidation; cache stampede, leases and early refresh (your H5 single-flight cache); Memcached at scale; Aerospike's hybrid memory (index in RAM, data on SSD); probabilistic structures: Bloom filters, Count-Min Sketch, HyperLogLog (frequency caps, unique users).
**Lab:** a consistent-hash ring with virtual nodes: add and remove nodes, measure moved keys and load spread; then a hot-key simulation and two mitigations.
**Exit check:**
1. Why does `hash(key) % n` hurt when n changes, and how does consistent hashing fix it?
2. A celebrity key gets 50% of reads. Three options and their costs.
3. Cache-aside vs write-through: what goes stale, and when?
4. Explain a cache stampede and two fixes.
5. Frequency capping for 1B users: exact vs Count-Min Sketch. What error do you accept?

## Weak spots

## Wins

## Notes

## Labs
