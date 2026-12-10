---
subject: distributed-systems
phase: 3
order: 33
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# D5 · Consensus and coordination
> Consensus: Raft, leader election, leases, ZooKeeper/etcd, Aeron Cluster, KRaft

- **Related:** [roadmap](../roadmap.md)
- **Phase/order:** from the three-track combined order (phase 3, slot 33); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** implement Raft and know what it costs. The biggest stage.
**Concepts:** why consensus (leader election, atomic commit, total order); FLP in one sentence; Paxos in one page; Raft in depth: terms, elections, log replication, commit index, safety argument, membership changes, snapshots; read paths (leader leases vs read index); ZooKeeper/etcd as coordination services (locks, leader election, config); Kafka's KRaft; Aeron Cluster (Raft for low-latency trading, links to Java S16).
**Lab:** Raft in Java on Maelstrom's `lin-kv` workload (the Maelstrom guide has a Raft chapter), step by step: election → replication → commit → linearizable reads, all under partitions.
**Exit check:**
1. Why does Raft need a majority, and why can two leaders exist at once without breaking safety?
2. Walk through a log conflict after a leader change, and how Raft repairs it.
3. Why isn't reading from the leader automatically linearizable?
4. When would you use ZooKeeper/etcd instead of running your own consensus?
5. Raft adds a network round trip per write. How does a trading system with Aeron Cluster still get low latency?

## Weak spots

## Wins

## Notes

## Labs
