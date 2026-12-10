---
id: systems-performance
code: perf
title: Systems performance
status: paused
weight: 1
started: 2026-10-27
deadline: none
tags: [build, capstone, estimate, explain, fix, gameday, lab, measure, predict, prove, reproduce, tool, untimed]
---
# Systems performance
> Where the time goes around your code: OS, CPU, memory, disk, network, containers, load and overload. Paused: opens through the gate after a review.

- **Goal:** job-change depth for staff-level backend roles (see `reference/market-requirements.md`).
- **Origin:** planned 2026-10-25/27 as a parked track; imported 2026-12-10.
- **Status:** paused. Before opening: review the roadmap (what stays, what goes, what's missing),
  record decisions under the roadmap's Changes, then polish the first stage's drafts.
- **Order with the other tracks:** the three-track combined order (phases 1–4, milestones M1–M4)
  lives in `subjects/distributed-systems/roadmap.md` (baseline, "Combined order").

## Drill rules (from the Oct 2026 plan)
Tags: **N** estimate · **P** predict · **R** reproduce · **E** explain · **F** fix · **V** prove · **M** measure · **T** tool · **B** build · **G** game day.
- 🔍 = **mystery lab**: Claude sets it up, you get the symptom only. Hypothesis before every command. The answer includes the command and the output line that proves it.
- **N** drills: write the estimate and the working before measuring. Within 2× counts as right.
- Linux drills run in the `perf-lab` VM; Kubernetes drills on k3s.
- Allowed: `man`, `--help`, the tool's docs. Think out loud before asking for hints.
- Translation to the current setup: "the log line" / "the result column" = `cu log --note`; the
  old fixed slots (Wed 45 / Sat 90 learning blocks, morning block) = the working system in
  `AGENTS.md`; tag letters are listed as each drill's `tags` (and kept in its Claude notes).
