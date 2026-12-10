---
subject: distributed-systems
phase: 1
order: 18
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# D11 · Design studio: the market's systems
> Design studio: RTB, exchange, ad analytics, market data, plus the classics

- **Related:** [roadmap](../roadmap.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 18); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** design the systems from the offers, timed, with numbers. 8 sessions = about 12 designs.
**Format:** 45 min, Claude as the interviewer, graded with the rubric (`subjects/distributed-systems/subject.md` § Design rubric). Each design ends with a one-page note in `subjects/distributed-systems/labs/`.
**The list** (order decided at the time; 📡💹 first):
1. RTB bidder (DSP) at 1M bid requests/s in 3 regions, 50 ms budget 📡
2. Ad impression and click aggregation (Kafka → ClickHouse), counts users can bill on 📡
3. Budget pacing and frequency capping across regions 📡
4. Real User Monitoring ingestion (RTB House's nice-to-have) 📡
5. A stock exchange: matching engine with a hot standby 💹
6. Market data distribution to 10 000 clients 💹
7. Smart order router 💹
8. Distributed rate limiter
9. Distributed key-value store (Dynamo/Aerospike-like)
10. Unique ID generator
11. Kafka-like distributed log
12. Notification / fan-out system, or a distributed job scheduler

**Exit check:** the D12 mocks.

## Weak spots

## Wins

## Notes

## Labs
