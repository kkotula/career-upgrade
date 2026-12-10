---
subject: distributed-systems
phase: 1
order: 12
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# D1 · Networks, RPC and protocols
> Networks, RPC and protocols: RPC semantics, idempotency, DNS, load balancing, HTTP/2, gRPC, cookies

- **Related:** [roadmap](../roadmap.md)
- **Phase/order:** from the three-track combined order (phase 1, slot 12); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** know what one network call really promises, and the protocols RTB House lists by name.
**Concepts:** RPC vs local calls; at-most-once, at-least-once and "exactly-once" (an effect, not a delivery); idempotency keys and deduplication; timeouts and retries (deep dive in P10 (`subjects/systems-performance/topics/p10-overload-and-resilience.md`)); DNS: TTLs, caching, GeoDNS, anycast; load balancing: L4 vs L7, round robin vs least-requests vs power of two choices, consistent client-side balancing; HTTP/1.1 vs HTTP/2 vs HTTP/3 (what each fixes); gRPC: deadlines, streaming, keep-alive; service discovery; cookies, third-party cookies and cookie syncing in AdTech; encoding and schema evolution (Avro, protobuf, SBE: compatibility rules). TCP internals stay in P6 (`subjects/systems-performance/topics/p06-network-and-i-o-models.md`).
**Lab:** Glomers *unique IDs*, then a Snowflake-style ID generator and its failure modes (clock going backwards).
**Exit check:**
1. A payment request times out. Is it safe to retry? Make it safe.
2. Why does "power of two random choices" balance load almost as well as least-loaded, at a fraction of the cost?
3. How does GeoDNS send a user to the nearest region, and why does failover through DNS take minutes?
4. What does HTTP/2 fix over HTTP/1.1, and what does it **not** fix (head-of-line blocking in TCP)?
5. Add a field to a message read by 50 services deployed at different times. What are the compatibility rules?

## Weak spots

## Wins

## Notes

## Labs
