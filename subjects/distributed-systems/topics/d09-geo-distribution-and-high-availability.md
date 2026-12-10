---
subject: distributed-systems
phase: 3
order: 41
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# D9 · Geo-distribution and high availability
> Geo-distribution and HA: multi-region, GeoDNS/anycast, failover, cells, tail at scale

- **Related:** [roadmap](../roadmap.md)
- **Phase/order:** from the three-track combined order (phase 3, slot 41); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** run in many regions and lose one without users noticing.
**Concepts:** single-region vs active-passive vs active-active; data locality and data residency; routing users (GeoDNS, anycast, latency-based); cross-region replication and conflicts; failover, RTO and RPO; static stability; cell-based architecture and blast radius; shuffle sharding; tail latency at fan-out and hedged requests (the mechanics are in P10 (`subjects/systems-performance/topics/p10-overload-and-resilience.md`)); graceful degradation (a bidder that bids less instead of failing); safe deployments across regions.
**Lab:** a 3-region simulation in Maelstrom (high latency between groups): measure what each replication choice from D3 costs in latency and in lost writes during a region partition.
**Exit check:**
1. Active-active vs active-passive for a bidder vs for an exchange. Why different?
2. Define RTO and RPO for a system you've built, and what sets each.
3. A region goes dark. Walk through the next 5 minutes of your design.
4. Why does fan-out to 100 servers make p99 the common case, and what do you do about it?
5. What is a cell-based architecture, and what does it cost you?

## Weak spots

## Wins

## Notes

## Labs
