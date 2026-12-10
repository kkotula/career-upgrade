---
subject: distributed-systems
phase: 1
order: 13
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# D3 · Replication
> Replication: leader/follower, multi-leader, leaderless, quorums, gossip, CRDTs

- **Related:** [roadmap](../roadmap.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 13); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** know every way to keep copies, and exactly how each loses data.
**Concepts:** leader/follower (sync vs async, replication lag, failover, split brain); read-your-writes, monotonic reads, consistent prefix; multi-leader and conflict resolution; leaderless (Dynamo): quorums (w + r > n), sloppy quorums and hinted handoff, read repair, anti-entropy with Merkle trees; gossip protocols; CRDTs (G-counter, PN-counter, OR-set).
**Labs:** Glomers *broadcast* (all parts, including efficiency targets under partitions) and *grow-only counter*.
**Market lens:** Aerospike and Cassandra-style stores in AdTech; hot standby replication at LMAX. 📡💹
**Exit check:**
1. Async replication, leader dies. Which writes are lost, and what can go wrong when the old leader comes back?
2. w + r > n: why does it still not give you linearizability?
3. Your broadcast solution: messages per operation and latency under a partition. Defend the topology.
4. Two users edit offline in a multi-leader setup. Three ways to resolve the conflict.
5. How does a G-counter converge without coordination?

## Weak spots

## Wins

## Notes

## Labs
