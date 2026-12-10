---
id: java-concurrency
code: jcc
title: Java concurrency
status: paused
weight: 1
started: 2026-10-27
deadline: none
tags: [build, capstone, explain, fix, lab, measure, predict, prove, reproduce, tool, untimed]
---
# Java concurrency
> Correct and fast concurrent Java on one JVM, up to low-latency techniques (trading, AdTech). Paused: opens through the gate after a review.

- **Goal:** job-change depth for staff-level backend roles (see `reference/market-requirements.md`).
- **Origin:** planned 2026-10-25/27 in the Obsidian vault as a parked track; migrated 2026-12-10.
- **Status:** paused. Before opening: review the roadmap (what stays, what goes, what's missing),
  record decisions under the roadmap's Changes, then polish the first stage's drafts.
- **Order with the other tracks:** the three-track combined order (phases 1–4, milestones M1–M4)
  lives in `subjects/distributed-systems/roadmap.md` (baseline, "Combined order").

## Drill rules (from the old drill bank)

- Targets assume you've done the stage's lesson. First attempts at 2–3× the target are normal (see CKAD Set 1).
- **Predict before you run.** Write the prediction in the result column or the log line first.
- Racy code is run many times (`Repeat`, jcstress), never once.
- **Broken labs** (marked 🧪) are written by Claude when the stage starts. Run them before reading the source, the same way as `broken-market.yaml`.
- Allowed: javadoc, JLS, `--help`. Think out loud before asking for a hint.
