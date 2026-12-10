---
subject: distributed-systems
phase: 1
order: 8
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# D2 · Time, order and clocks
> Time, order, clocks: skew, Lamport, vector clocks, HLC, leases, fencing

- **Related:** [roadmap](../roadmap.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 8); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** stop trusting wall clocks, and know what to use instead. This is happens-before again (Java S3), across machines.
**Concepts:** physical clocks, NTP and skew, monotonic vs time-of-day clocks; Lamport clocks; vector clocks; hybrid logical clocks; causality and concurrent events; total order broadcast; leases and why a paused process breaks them (GC pause!); fencing tokens; TrueTime (Spanner) as the "pay for a bounded clock" option.
**Lab:** a simulator of 3 nodes with skewed clocks: last-write-wins loses a write; then Lamport and vector clocks detect what really happened.
**Exit check:**
1. Why is "last write wins" with wall clocks dangerous? Show a lost write on a timeline.
2. Lamport vs vector clocks: what can each tell you?
3. A lock holder has a 10 s lease and a 15 s GC pause. Draw what happens, then fix it with a fencing token.
4. How is distributed happens-before like the JMM's, and how is it different?
5. What does Spanner buy with TrueTime, and what does it cost?

## Weak spots

## Wins

## Notes

## Labs
