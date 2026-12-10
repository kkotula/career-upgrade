---
id: perf-085
subject: systems-performance
topic: p11-data-layer
kind: build
minutes: 25
level: 2
tags: [reproduce, tool, explain]
created: 2026-10-27
status: draft
legacy: P11.4
---
# db-locks
> two transactions updating the same rows in opposite order (DB deadlock), then one long transaction blocking others.

## Task
two transactions updating the same rows in opposite order (DB deadlock), then one long transaction blocking others. Find both in `pg_locks` and `pg_stat_activity`.

## Constraints
(to write when the stage opens)

## Done when
(to write when the stage opens)

## Vary it
(to write when the stage opens)

## Claude notes (spoilers)
- Original id P11.4 (Oct 2026 plan); proof-ladder tags R T E; original target 25 min.

