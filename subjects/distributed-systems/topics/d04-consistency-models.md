---
subject: distributed-systems
phase: 1
order: 17
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# D4 · Consistency models
> Consistency models: linearizable → eventual, session guarantees, CAP, PACELC

- **Related:** [roadmap](../roadmap.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 17); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** name the guarantee a system gives, and how a checker proves it doesn't.
**Concepts:** linearizability, sequential consistency, serializability (and strict serializability), causal consistency, eventual consistency, session guarantees; CAP stated correctly; PACELC; why linearizability is expensive (and when you need it: locks, leader election, uniqueness); how Jepsen/Knossos/Elle check histories.
**Lab:** break your own D3 store on purpose until Maelstrom's checker reports a linearizability violation, and read its output.
**Exit check:**
1. Linearizable vs serializable: one example that is one and not the other.
2. Explain CAP without the "pick two" slogan.
3. What does PACELC add that CAP misses?
4. Read a checker's failing history out loud: which operation made it impossible?
5. Which parts of an RTB system need strong consistency, and which can be eventual?

## Weak spots

## Wins

## Notes

## Labs
