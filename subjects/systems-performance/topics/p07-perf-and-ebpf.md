---
subject: systems-performance
phase: 2
order: 26
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# P7 · perf and eBPF
> Advanced tracing: perf in depth, eBPF tools, `bpftrace`

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 2, slot 26); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** answer any "what is this process doing?" question at the kernel level, safely.
**Concepts:** tracepoints, kprobes, uprobes, `perf` record/report/trace, the bcc tools, `bpftrace` one-liners, overhead of tracing (`strace` vs eBPF).
**Exit check:**
1. Why is `strace` risky in production and eBPF usually not?
2. Name 6 bcc tools and the question each answers.
3. Write a `bpftrace` one-liner from memory: syscall counts by process.
4. kprobe vs tracepoint: what's the trade-off?
5. Investigate an unknown binary out loud: which tools, in which order?

## Weak spots

## Wins

## Notes

## Labs
