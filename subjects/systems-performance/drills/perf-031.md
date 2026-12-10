---
id: perf-031
subject: systems-performance
topic: p04-memory
kind: build
minutes: 20
level: 2
tags: [reproduce, tool, explain]
created: 2026-10-27
status: draft
legacy: P4.6
---
# swap-and-oom
> in a 2 GB VM, a process grows to 3 GB.

## Task
in a 2 GB VM, a process grows to 3 GB. Watch `vmstat` `si`/`so`, latency and major faults. Then let the OOM killer act: find it in `dmesg`, and change the victim with `oom_score_adj`.

## Constraints
(to write when the stage opens)

## Done when
(to write when the stage opens)

## Vary it
(to write when the stage opens)

## Claude notes (spoilers)
- Migrated 2026-12-10 from the vault drill bank: id P4.6, tags R T E, target 20 min, status ⏳.

