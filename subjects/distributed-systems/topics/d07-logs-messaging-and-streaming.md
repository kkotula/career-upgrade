---
subject: distributed-systems
phase: 3
order: 36
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# D7 · Logs, messaging and streaming
> Logs, messaging, streaming: Kafka internals, delivery semantics, ordering, event sourcing, windows

- **Related:** [roadmap](../roadmap.md)
- **Phase/order:** from the three-track combined order (phase 3, slot 36); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** know Kafka inside out, and when a log is the right backbone.
**Concepts:** the log as a data structure; Kafka internals: partitions, segments, replication, ISR, `acks`, `min.insync.replicas`, idempotent producer, transactions, consumer groups, rebalancing, offsets, log compaction; ordering (per partition only); delivery semantics end to end; backpressure; event sourcing and CQRS; stream processing: event time vs processing time, windows, watermarks, late data, state stores; queues vs logs (RabbitMQ vs Kafka); Aeron vs Kafka.
**Labs:** Glomers *Kafka-style log*; then Kafka on k3s: kill a broker under load with different `acks` settings and count lost or duplicated messages.
**Market lens:** RTB House runs Kafka; trading systems use sequenced logs (the LMAX journal, Chronicle Queue). 📡💹
**Exit check:**
1. `acks=1` vs `acks=all` with `min.insync.replicas=2`: which failures lose data?
2. How does Kafka give "exactly-once", and where does that promise end?
3. Why does Kafka only guarantee order per partition, and how do you choose a key?
4. A consumer rebalance in the middle of processing: what can happen, and how do you make it safe?
5. Counting ad clicks per minute with late events: windows, watermarks, and what you do with a click that arrives 10 minutes late.

## Weak spots

## Wins

## Notes

## Labs
