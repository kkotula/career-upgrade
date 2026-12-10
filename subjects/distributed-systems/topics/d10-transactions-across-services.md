---
subject: distributed-systems
phase: 3
order: 37
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# D10 · Transactions across services
> Transactions across services: isolation anomalies, 2PC, sagas, outbox, exactly-once effects, deterministic DBs

- **Related:** [roadmap](../roadmap.md)
- **Phase/order:** from the three-track combined order (phase 3, slot 37); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** keep data correct when one operation touches many services.
**Concepts:** ACID; isolation levels and their anomalies (dirty read, lost update, write skew, phantoms); snapshot isolation; serializable via 2PL vs SSI; two-phase commit and why it blocks; sagas and compensation; the transactional outbox; idempotent consumers; "exactly-once" effects end to end; deterministic databases (Calvin) and how they mirror the LMAX sequencer.
**Labs:** Glomers *totally-available transactions*; then a saga (reserve budget → place bid → confirm) with failure injection.
**Exit check:**
1. Show write skew with a concrete example, and which isolation level prevents it.
2. Why does 2PC block, and what happens if the coordinator dies after "prepare"?
3. Saga vs 2PC: when each?
4. Why do you need an outbox to publish an event after a DB write?
5. How does a deterministic sequencer (LMAX, Calvin) avoid distributed transactions?

## Weak spots

## Wins

## Notes

## Labs
