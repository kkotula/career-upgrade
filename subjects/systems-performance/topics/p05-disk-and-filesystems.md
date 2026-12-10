---
subject: systems-performance
phase: 2
order: 24
status: not-started
confidence: 1
origin: baseline
added: 2026-10-27
updated: 2026-12-10
---
# P5 · Disk and filesystems
> Disk: IOPS vs throughput vs latency, `fsync`, write-back, append-only logs, disk full

- **Related:** [roadmap](../roadmap.md) · [lessons](../lessons.md)
- **Phase/order:** from the three-track combined order (phase 2, slot 24); see `subjects/distributed-systems/roadmap.md`.

## Plan (from the 2026-10-27 roadmap)
**Goal:** understand storage latency, durability and why some designs write so fast.
**Concepts:** IOPS vs throughput vs latency, random vs sequential, page cache and write-back, `fsync` and group commit, `%util` on SSDs, append-only logs and LSM trees, deleted-but-open files.
**Exit check:**
1. Why does writing with `fsync` per record cost so much, and how do databases get around it?
2. `iostat` shows `%util` 100% on an NVMe drive. Saturated?
3. Why are Kafka and LSM-tree databases fast at writes?
4. `df` says the disk is full, `du` finds nothing big. What happened?
5. What does `write()` returning successfully guarantee?

## Weak spots

## Wins

## Notes

## Labs
