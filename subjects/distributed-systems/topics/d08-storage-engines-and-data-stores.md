---
subject: distributed-systems
phase: 3
order: 35
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# D8 · Storage engines and data stores
> Storage engines: B-tree vs LSM, WAL, columnar (ClickHouse, BigQuery), inverted index, object storage

- **Related:** [roadmap](../roadmap.md)
- **Phase/order:** from the three-track combined order (phase 3, slot 35); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** know how each store in the offers stores bytes, so you can say why it was picked.
**Concepts:** B-trees vs LSM trees (memtable, SSTables, compaction, write and read amplification, Bloom filters); the write-ahead log; row vs column storage, compression and vectorised execution (ClickHouse, BigQuery); inverted indexes (Elasticsearch); object storage (S3, MinIO); in-memory + SSD stores (Aerospike); choosing a store from access patterns. Operating them (indexes, pools, query plans) is P11 (`subjects/systems-performance/topics/p11-data-layer.md`).
**Lab:** a tiny LSM key-value store in Java: WAL, memtable, flush to sorted files, Bloom filter, one compaction strategy, crash recovery (reuses your J16.2 journal).
**Exit check:**
1. Why are LSM trees fast at writes, and what do they pay on reads?
2. Why is ClickHouse fast for "clicks per campaign per hour" and slow for single-row updates?
3. What does Aerospike keep in RAM and what on SSD, and why does that fit AdTech?
4. Pick stores for user profiles, budgets, impression logs and reporting in a bidder. Defend each.
5. What does the WAL protect, and what does `fsync` cost (see P5)?

## Weak spots

## Wins

## Notes

## Labs
