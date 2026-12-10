---
subject: systems-performance
phase: 2
order: 19
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# P3 · CPU and scheduling
> CPU: user/sys, load average, run queue, context switches, IPC, branches, flame graphs, off-CPU

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 2, slot 19); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** know where CPU time goes, and where time goes when it's **not** on the CPU.
**Concepts:** user vs system time, Linux load average (includes uninterruptible sleep), run queue latency, voluntary vs involuntary context switches, IPC and stall cycles, branch prediction, CPU frequency, on-CPU and off-CPU flame graphs.
**Exit check:**
1. Load average is 16 on an 8-core box and CPU is 30%. What's going on?
2. What does low IPC tell you, and what doesn't it?
3. Voluntary vs involuntary context switches: which points to locks or I/O, which to CPU contention?
4. Why do you need off-CPU analysis, and how do you do it?
5. How do you get readable Java frames in `perf`?

## Weak spots

## Wins

## Notes

## Labs
