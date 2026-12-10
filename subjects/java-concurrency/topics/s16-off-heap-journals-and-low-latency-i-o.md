---
subject: java-concurrency
phase: 2
order: 30
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# S16 · Off-heap, journals and low-latency I/O
> Off-heap, journals and low-latency I/O: `MemorySegment`, mmap, SBE, NIO/Netty, **Aeron**

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 2, slot 30); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** move bytes without garbage: in memory, to disk and over the network.
**Lesson:** L14 (`subjects/java-concurrency/lessons.md` § L14). The OS side is P6 (`subjects/systems-performance/topics/p06-network-and-i-o-models.md`).
**Tools:** JMH, async-profiler, Netty, Aeron, SBE, Chronicle Queue, `ss`/`tcpdump`.
**Concepts:** heap vs direct `ByteBuffer`; the FFM API (`MemorySegment`, `Arena`); memory-mapped files and `force()`; flyweights over buffers; binary encodings (SBE vs protobuf vs JSON); append-only journals and replay; NIO `Selector` and the reactor pattern; Netty's event loop, pipeline and pooled `ByteBuf`; `TCP_NODELAY`, socket buffers; UDP unicast vs multicast; Aeron publications, subscriptions, IPC vs UDP, Archive (record/replay) and Cluster (Raft, a teaser for D5 (`subjects/distributed-systems/topics/d05-consensus-and-coordination.md`)); FIX (session vs application layer, QuickFIX/J) and kernel bypass, as awareness only.
**Gotchas:** direct buffers freed only by GC; forgetting `flip()`; a blocking call on the event loop; Nagle on request/response; a JSON parser on the hot path; assuming UDP delivers, or in order.
**Exit check:**
1. Heap vs direct vs mapped memory: who allocates, who frees, what the GC sees.
2. Why does a memory-mapped journal survive `kill -9` but not a power cut? What does `force()` buy?
3. How does one Netty thread serve 10 000 connections, and what kills it?
4. Why do trading systems use SBE or fixed layouts instead of JSON? Show your numbers.
5. Aeron vs Kafka: what is each built for? (You'll answer it again in D7 (`subjects/distributed-systems/topics/d07-logs-messaging-and-streaming.md`).)

## Weak spots

## Wins

## Notes

## Labs
