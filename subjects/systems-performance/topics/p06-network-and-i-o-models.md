---
subject: systems-performance
phase: 2
order: 23
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# P6 · Network and I/O models
> Network and I/O models: RTT, bandwidth-delay product, TCP, Nagle, keep-alive, ports, backlog, DNS, TLS, epoll

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 2, slot 23); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** see a network call as RTTs, windows and queues, and know the classic traps.
**Concepts:** RTT and bandwidth, the bandwidth-delay product, TCP handshake, slow start and congestion control, Nagle + delayed ACK, keep-alive and connection pools, `TIME_WAIT` and ephemeral ports, listen backlog, retransmits, DNS (and Kubernetes `ndots`), TLS handshake cost, HTTP/1.1 vs HTTP/2, blocking vs `epoll` vs virtual threads, serialization cost.
**Exit check:**
1. How many round trips before the first byte of a new HTTPS request? How does keep-alive change it?
2. Why can a single TCP connection get 10 Mbit/s on a 1 Gbit/s link?
3. Explain the 40 ms Nagle + delayed ACK stall.
4. Why do short-lived connections run out of ports, and what fixes it?
5. Why can a pod's DNS lookup cost 5 queries?

## Weak spots

## Wins

## Notes

## Labs
