---
id: distributed-systems
code: dist
title: Distributed systems
status: paused
weight: 1
started: 2026-10-27
deadline: none
tags: [build, design, estimate, explain, predict, read, untimed, verify]
---
# Distributed systems
> Many machines: failure, time, replication, consistency, consensus, partitioning, streaming, and system design. Paused: opens through the gate after a review.

- **Goal:** job-change depth for staff-level backend roles (see `reference/market-requirements.md`).
- **Origin:** planned 2026-10-25/27 as a parked track; imported 2026-12-10.
- **Status:** paused. Before opening: review the roadmap (what stays, what goes, what's missing),
  record decisions under the roadmap's Changes, then polish the first stage's drafts.
- **Order with the other tracks:** the three-track combined order (phases 1–4, milestones M1–M4)
  lives in `subjects/distributed-systems/roadmap.md` (baseline, "Combined order").

## Drill rules (from the Oct 2026 plan)
Tags: **N** estimate · **P** predict · **B** build · **V** verify (checker passes under faults) · **E** explain · **R** read · **D** design.
- **Estimate and predict in writing first.** In the log line or at the top of the lab's README.
- Labs run on Maelstrom with faults on (`--nemesis partition`, latency), not only on the happy path.
- **E** drills: draw the timeline (nodes as columns, time going down), then explain it out loud.
- **R** drills happen in learning blocks (Wed 45 / Sat 90), never in the morning block.
- Allowed during labs: the Maelstrom docs, the paper, javadoc. Think out loud before asking for a hint.
- Translation to the current setup: "the log line" / "the result column" = `cu log --note`; the
  old fixed slots (Wed 45 / Sat 90 learning blocks, morning block) = the working system in
  `AGENTS.md`; tag letters are listed as each drill's `tags` (and kept in its Claude notes).

## Design rubric (from the Oct 2026 plan)
Used for every **D** drill and the D12 mocks. Each line 0–2, pass = 14/20 with no zero.

| # | Criterion | 2 means |
|---|---|---|
| 1 | Requirements | Functional + non-functional, scoped in under 5 min, numbers asked for |
| 2 | Estimates | QPS, storage, bandwidth, machines; within 2–3× of Claude's |
| 3 | API and data model | Concrete, versionable, matches the access patterns |
| 4 | High-level design | Every box has a reason; the request path is walked end to end |
| 5 | Data stores | Each store picked from access patterns, with a named alternative |
| 6 | Deep dive | One component taken to the level of the offers (internals, numbers) |
| 7 | Failure | What happens when each piece dies, slows down or is partitioned |
| 8 | Consistency | Says which data needs which guarantee, and why |
| 9 | Bottlenecks and scale | Names the first thing to break at 10×, and the fix |
| 10 | Communication | Drives the interview, checks in, trade-offs said out loud |
