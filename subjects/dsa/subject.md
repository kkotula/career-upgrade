---
id: dsa
code: dsa
title: Data structures and algorithms (NeetCode)
status: active
weight: 2
started: 2026-12-10
deadline: none
tags: [foundations, arrays, hashing, two-pointers, stack, binary-search, sliding-window, linked-list, trees, tries, heap, backtracking, graphs, dp, intervals, greedy, bit-manipulation, math, easy, medium, hard, python]
---
# Data structures and algorithms (NeetCode)
> Coding-interview problem solving, from scratch, along the NeetCode roadmap. For staff-level job interviews in 2027.

- **Goal:** pass the coding rounds of staff/senior backend interviews: solve unseen mediums in
  ~25 min while talking, with correct complexity and tests.
- **Starting point (2026-12-10):** from scratch. An earlier run (Java, about half the roadmap)
  is deliberately not carried over: no prior state assumed.
- **Languages (Krzysztof, 2026-12-10):** Python first (doubles as Python practice for
  `ai-engineering`), then Java, his default language, for fluency in both. The first attempt is
  in Python; the re-solve in Java happens when the drill comes back due (`cu log ... --variant java`),
  so a problem doesn't cost two solves in one day. Interview language: decide closer to interviews.
- **All state lives here.** No spreadsheets or external trackers: every problem is a drill,
  every attempt a `cu log`.
- **Solutions:** `subjects/dsa/labs/2026-12-neetcode/` (layout in its README): one file per
  problem and language.
- **Opened:** 2026-12-10 by Krzysztof's decision, as part of Block B. Not job-hunting yet, but
  wants to be interview-ready if a sensible offer comes along.

## Problem drills
Each problem is one drill (`cu drill new dsa --topic <topic> --kind code --minutes <n> --tags <topic-tag>,<difficulty> --title "<problem name>"`):
- **Task:** the problem's name, its link (neetcode.io or leetcode.com), a one-line summary
  **in our own words** (never paste the problem statement), and the solution file path.
- **Constraints:** the target time/space complexity; Python first, Java on the re-solve.
- **Done when:** all tests pass on the site; time and space complexity stated; 2–3 edge cases named.
- **Vary it:** re-solve from scratch after a gap; a different approach (e.g. iterative vs
  recursive); explain it out loud as in an interview.
- **Minutes:** easy 15, medium 25, hard 40.
- **Grades:** `pass` = solved alone within target; `hard` = solved with a hint or over target;
  `fail` = needed the solution. Think out loud before asking for a hint.
