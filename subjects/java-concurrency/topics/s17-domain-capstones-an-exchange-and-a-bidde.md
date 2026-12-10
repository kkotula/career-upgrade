---
subject: java-concurrency
phase: 2
order: 32
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S17 · Domain capstones: an exchange and a bidder
> Domain capstones: matching engine + bidder, with numbers

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 2, slot 32); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** one portfolio-grade project per flavour, measured. These become your interview stories ("tell me about a hard performance problem").
**Concepts:** order book (price-time priority, price levels, limit/market/IOC orders, cancel/replace); the sequencer → matcher → publisher pipeline; event sourcing, snapshots and deterministic replay; hot standby; OpenRTB request/response; a 50 ms bidder budget split into steps; a targeting index; budget pacing (token bucket); frequency caps (exact vs sketches); win notices; logging to Kafka off the hot path.
**Reading:** the LMAX architecture (Fowler's article, the QCon slides), an RTB system design walkthrough, the Aerospike AdTech reference architecture. Links in `reference/market-requirements.md`.
**Exit check:**
1. Why is the matching engine single-threaded, and how does it still handle millions of orders a second?
2. How does deterministic replay give you recovery and a hot standby? What breaks determinism?
3. Walk through your bidder's 50 ms budget, measured.
4. Where does your order book spend its p99.99? Show the evidence.
5. What changes to run the bidder in three regions? (Bridge to D9 (`subjects/distributed-systems/topics/d09-geo-distribution-and-high-availability.md`).)

## Weak spots

## Wins

## Notes

## Labs
