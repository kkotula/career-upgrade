---
id: perf-035
subject: systems-performance
topic: p05-disk-and-filesystems
kind: build
minutes: 20
level: 2
tags: [predict, measure, explain]
created: 2026-10-27
status: draft
legacy: P5.2
---
# fsync
> write 10 000 small records (a) without `fsync`, (b) `fsync` after each, (c) `fsync` every 100 (group commit).

## Task
write 10 000 small records (a) without `fsync`, (b) `fsync` after each, (c) `fsync` every 100 (group commit). Predict throughput for each. What does each risk on a power cut?

## Constraints
(to write when the stage opens)

## Done when
(to write when the stage opens)

## Vary it
(to write when the stage opens)

## Claude notes (spoilers)
- Original id P5.2 (Oct 2026 plan); proof-ladder tags P M E; original target 20 min.

