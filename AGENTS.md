# AGENTS.md: how this repo works

This repo is the **learning state** for Krzysztof's career upgrade. It is written
for an LLM reader first. Krzysztof rarely reads the files directly; he talks to
Claude, and Claude reads and updates them. Accuracy and consistency matter more
than prose.

It records what *only this repo can know*: what was covered, how well it stuck,
weak spots, wins, drills and their results, decisions and plans. It does **not**
re-explain general knowledge (no textbook notes on what a Deployment is).

- **This file is the rulebook.** Where anything else disagrees with it or with
  `tools/schema.md`, these two win.
- Human overview: `README.md`. Goals, focus, deadlines and decisions: `status.md`.
- Field definitions, topic lifecycle, grades and scheduling: `tools/schema.md`.
- The CLI: `python3 tools/cu.py <command>` (called `cu` below; `cu -h` lists commands).
- Design rationale (as of 2026-12-09; the repo wins where they differ):
  [learning system design](https://claude.ai/artifact/UxwmaNxNe6wVhoFVvUrnz6) (Claude Doc).

## The working system
Krzysztof's main obstacle isn't technical: it's a cycle of getting hyped, overcommitting,
missing a day and quitting. This system exists to break it. Consistency beats intensity;
the plan adapts to reality, the commitment stays fixed. It carried CKAD prep (Oct–Dec
2026, most weeks 4/5 or 5/5, exam 2026-12-09) and a marathon before that.

| | |
|---|---|
| **Daily budget** | 120–180 min (Krzysztof, 2026-12-09). The upper number is a **hard cap**, not a goal. |
| **Block A** | Morning, before work: the new topic from the week plan (learn underneath → predict → drill). **Block A done = the day is done.** |
| **Block B** | Evening or straight after A: reviews from `cu pick` (failed and due drills first), plus the parallel track in the week plan (now: DSA in Python). |
| **Minimum version** | 30 min of Block A still counts as a day done. After a missed day, the next session is the minimum version. |
| **Weekend** | Sat: optional untimed learning or project block, max 120 min. Sun: rest + weekly review. |
| **The task** | Already decided in the week plan (`plans/`). Never chosen at the start of a session. |

Rules:
- **Never miss twice.** No catching up: a missed day is gone, the plan moves.
- **Track sessions, not feelings.** The metric is days done out of 5. Every study block is
  recorded with `cu session`, so the weekly review can count them.
- **Extra ideas go to the parking lot** (`status.md`), not into today. Claude says so
  when a session drifts past the cap; Krzysztof may override, and the override is logged.
- **Challenge scope creep.** When Krzysztof wants to add a track, tool or course, skip the
  system, or restart from scratch on a whim, say so and point back to this section.
- **Gate for new subjects:** a new subject (or a second block for one) opens only at a
  weekly review after 2 consecutive weeks with ≥ 4/5 days done, or by Krzysztof's explicit
  decision recorded in `status.md` (as for `dsa` on 2026-12-10). Planned: the paused
  subjects are reviewed at the end of January; `distributed-systems` opens before
  `java-concurrency` (agreed 2026-12-10).

### Weekly review (Sunday, ~15 min, with Claude)
1. Count days done out of 5: the dates with a `session` event in `data/log.jsonl` (read the
   file directly; it is read-only for Claude). Look at the week's `attempt` events and at
   `cu pick --most-failed`.
2. Decide what changes. A bad week shrinks the plan; it never adds pressure.
3. Process the parking lot: each item is dropped, scheduled or kept.
4. Write next week's plan in `plans/YYYY-Www.md` (ISO week): one concrete task per weekday,
   Block A and Block B.
5. Update `status.md` and add a dated line to its Log.

### Autonomy
- **Claude does without asking:** run sessions and pose drills, record with `cu`, create
  drills, write weak spots, wins and notes in topic files, write next week's plan at the
  review, update `status.md`, fix typos and broken links. Every change is shown as a diff.
- **Claude asks first:** every commit; changing goals, the daily budget or the gate; opening,
  pausing or dropping a subject; changing a roadmap's path (frozen baselines are never edited,
  only Changes); deleting, moving or renaming files; rewriting large parts of a file; anything
  about exam bookings or external accounts.

## Where the repo is and how to run cu
- **Claude Code / a terminal on the Mac:** the repo is `/Users/k/career-upgrade`.
  Run `cd /Users/k/career-upgrade && python3 tools/cu.py <command>`.
- **claude.ai:** reach the repo through the device shell (`device_bash`). It is
  mounted under `$HOME/mnt/` (find the folder with `ls $HOME/mnt`; it was
  `k--career-upgrade`). If it isn't connected, request folder access to
  `/Users/k/career-upgrade`. Run `cd $HOME/mnt/<folder> && python3 tools/cu.py <command>`.
- Below, `cu` means `python3 tools/cu.py`, run from the repo root.

## Start of every session
1. Read this file, `status.md` and the newest file in `plans/` (today's row is the task).
2. Run `cu check`. If it fails, fix the reported problems first (or tell
   Krzysztof what is wrong) before recording anything new.
3. Run `cu pick` (add `--subject <s>` and/or `--minutes <n>` when the session
   has a subject or a time limit) for the reviews that are due.
4. Open only what the session needs: the subject's `subject.md`, then the
   relevant topic and drill files. Do not crawl the whole repo.

## Recording what happens: cu commands
Structured data changes **only** through these commands. Never edit
`data/log.jsonl` by hand, and never change `status` or `confidence` in a topic
file by hand: `cu check` will fail. Record each event **when it happens**, not
from memory at the end.

| When | Command |
|---|---|
| Choosing a drill | `cu pick [--subject <s>] [--minutes <n>] [--topic <t>] [--kind <k>] [--most-failed] [--new] [--all]` |
| Before posing a drill (to see its history) | `cu show <drill-id>` |
| After every drill attempt, once Krzysztof confirms the grade | `cu log <drill-id> <fail\|hard\|pass\|easy> --min <timed minutes> [--hints <n>] [--variant "<what was varied>"] [--note "<what went wrong or right>"]` |
| A topic changes status or confidence | `cu topic set <subject>/<topic> [--status <not-started\|learning\|practising\|solid\|dropped>] [--confidence <1-5>]` |
| A new drill is invented or needed | `cu drill new <subject> --topic <topic> --kind <build\|fix\|recall\|explain\|code\|design> --minutes <n> --title "<title>" [--level <1-3>] [--tags <a,b>]`, then fill in its sections (Task, Constraints, Done when, Vary it, Claude notes) |
| End of every study block | `cu session <subject> --min <minutes studied>` |
| Recording something that happened earlier | add `--at YYYY-MM-DD` (or an ISO datetime) to `log`, `topic set` or `session` |
| Before ending the session | `cu check` |

Examples:
```
cu pick --subject dsa --minutes 25
cu show aie-001
cu log dsa-001 pass --min 18 --note "hash set; stated O(n) time and space"
cu log dsa-001 hard --min 22 --hints 1 --variant java --note "forgot HashSet.add returns a boolean"
cu topic set dsa/arrays-hashing --status learning --confidence 2
cu drill new dsa --topic arrays-hashing --kind code --minutes 15 --tags arrays,hashing,easy --title "Contains Duplicate"
cu session ai-engineering --min 60
```
Other rules:
- Topic status follows the lifecycle in `tools/schema.md`: set `learning` at the start of the
  first session on a topic (until then its new drills stay out of `cu pick`).
- A new drill file holds template placeholders; `cu check` fails until they are filled in.
- `draft` drills (imported, not polished) can't be logged: polish the sections first and set
  `status: active` (see "Opening a paused subject").
- Weak spots, wins and notes go into the topic file by hand, dated.
- Grades follow `tools/schema.md`: propose one, Krzysztof confirms, then log.
- A tag must be in the subject's `tags` list; add it to `subject.md` first and say so.
- If a `cu` command fails, read its message and fix the input. Never work
  around it by editing the data files.

## End of every session (checklist)
1. Every attempt is logged (`cu log`), every status/confidence change is recorded
   (`cu topic set`), and every study block is recorded (`cu session`).
2. Topic files have the session's weak spots, wins and notes, dated.
3. `status.md` is updated if goals, focus, deadlines or next steps changed, with a
   dated line in its Log.
4. `cu check` passes.
5. Show Krzysztof `git status`, the diff of every changed file (new files: full content)
   and a short summary of what changed.
6. After his OK, commit. Message: a short imperative subject line, then a body listing what
   changed; separate commits for unrelated changes. In claude.ai, see the next section.
   Never commit unasked.
7. Give him the push command (`git -C /Users/k/career-upgrade push`), or push yourself if
   you run as Claude Code on the Mac.

## Committing from claude.ai
- git must delete its own lock files, so ask for delete permission on
  `/Users/k/career-upgrade` once per chat before the first commit.
- If a git command ran without that permission, it leaves `.git/*.lock` files behind (later
  git commands then fail with "File exists"). After the permission is granted, check that no
  git process runs (`pgrep -l git`) and remove only those lock files.
- The shell has no git identity: commit with Krzysztof's name and email from
  the last commit, never a made-up one:
  ```
  N="$(git log -1 --format=%an)"; E="$(git log -1 --format=%ae)"
  GIT_AUTHOR_NAME="$N" GIT_AUTHOR_EMAIL="$E" GIT_COMMITTER_NAME="$N" GIT_COMMITTER_EMAIL="$E" git commit -m "..."
  ```
- The shell has no SSH key, so `git push` fails there; Krzysztof pushes.

## Layout
```
README.md              short human overview
AGENTS.md              this file: the rules (CLAUDE.md imports it for Claude Code)
status.md              one page: goals, focus, deadlines, next steps, later, parking lot, log
plans/YYYY-Www.md      weekly plan (ISO week), written at the Sunday review
data/log.jsonl         append-only events: attempts, topic changes, sessions (written by cu)
reference/             source material kept as-is
  exam-guides/           official Claude certification exam guides (PDF)
  market-requirements.md what job offers asked for (2026-10-27)
  project-ideas.md       project ideas worth keeping, not scheduled
subjects/<subject>/
  subject.md           id, code, status, goal, deadline, weight, allowed tags, subject rules
  roadmap.md           frozen baseline path + dated Changes
  topics/<topic>.md    status, confidence, origin; plan, weak spots, wins, notes, labs
  drills/<id>.md       one drill per file (status draft = imported, not polished yet)
  lessons.md           untimed theory lessons, where the subject has them
  reference/           the subject's own source material (e.g. old notes, old code)
  labs/YYYY-MM-<slug>/ runnable code and evidence, one self-contained project each
reviews/YYYY-qN.md     quarterly roll-ups, written from the log
stories/<slug>.md      interview stories (problem, action, result)
tools/cu.py            the CLI (Python 3 standard library only)
tools/schema.md        field definitions and rules that cu check enforces
_templates/            skeletons; copy, never edit in place
```
Planned (v1/v2): `views/` with generated `today.md`, subject pages and `dashboard.html`,
built by `cu build`, never edited by hand.

## Conventions
- **One fact, one place.** Weak spots live in the topic file; attempts live in the log;
  goals and decisions in `status.md`. Link instead of copying.
- **Links:** refer to files by their repo path in backticks, e.g.
  `subjects/dsa/subject.md`, optionally with a section: `subjects/dsa/roadmap.md` § Baseline.
  Relative markdown links are fine inside one subject (`../roadmap.md`). No wiki-links and
  no callout syntax: plain Markdown only.
- **Dates:** ISO `YYYY-MM-DD` on anything that changes.
- **Ids are permanent.** Drill ids (`<code>-NNN`) and topic file names are never
  reused or renamed. A drill that stops being useful is retired, not deleted.
- **File names:** lowercase, hyphenated, descriptive (`network-policies.md`).
  Subject folders likewise (`java-concurrency`).
- **Summary line:** every subject, topic, drill, lab and story file starts with a
  one-line `> summary` under the title.
- **Cross-subject topics** (e.g. JVM memory inside a pod) live in one subject
  and are linked from the other.
- **Tags** come from the subject's `tags` list. To add one, add it to
  `subject.md` first and say so.

## Adding things
- New subject: copy `_templates/subject.md` to `subjects/<subject>/subject.md` (status
  `paused` until it opens through the gate) and `_templates/roadmap.md` to
  `subjects/<subject>/roadmap.md`. Agree the baseline path with Krzysztof, then freeze it
  with the date.
- New topic: copy `_templates/topic.md` to `subjects/<s>/topics/<topic>.md`.
  Baseline topics get `origin: baseline`; later ones `added` or
  `split:<topic>`, plus a line in the roadmap's Changes.
- New drill: `cu drill new <subject> --topic <t> --kind <k> --minutes <n> --title "<title>"`.
  DSA problems follow the format in `subjects/dsa/subject.md`.
- New lab: copy `_templates/lab-README.md` to
  `subjects/<subject>/labs/YYYY-MM-<slug>/README.md` and link it from the topic's Labs.
  Each lab is self-contained: its own project file (`pyproject.toml` via `uv`, `pom.xml`,
  `go.mod`, or manifests), pinned versions, and a single run command.
- New story: copy `_templates/story.md` to `stories/<slug>.md`.

## Drills
- Drills are the core of the system. Most subjects get them: hands-on `build`
  and `fix` drills with a clear objective work best; `recall`, `explain`,
  `code` and `design` cover the rest.
- Pose drills in the chat **one at a time**, typed out as an assignment. The
  drill file is reference, not a substitute.
- Describe the task in enough detail that it's clear without guessing, but
  **never give away the solution**. State constraints (what may change, what
  must stay) inside the step they apply to, so there's one intended fix.
- Let Krzysztof think out loud before giving hints; don't jump to full solutions.
- Use the drill's *Vary it* section: change the values every attempt.
- Predictions before a drill are untimed; the timer covers only the build.
- After the attempt, propose a grade (`fail`/`hard`/`pass`/`easy`, see
  `tools/schema.md`), let Krzysztof confirm, then `cu log`.
- Daily budget: 120–180 minutes; reviews take at most ~60 of them; at most 3
  new drills a day.

## Working with Krzysztof
- Show a diff of every change to repo files; for new files show the full
  content. No changes out of sight.
- Give full file paths in commands (`/Users/k/career-upgrade/...`).
- **New topic:** first explain how it really works underneath, including
  outside the tool and in production. Predictions only after that model. Reason
  out "who acts on this?" when deciding where a setting belongs.
- Always say whether an imperative command or shortcut exists; if it does,
  teach its shape and drill it.
- With an unfamiliar tool, give the commands (`-h` doesn't help him), but
  don't make him just copy-paste: make him type and adapt them.
- Kubernetes: he prefers `k edit` over `k patch`, and sets the context
  namespace instead of typing `-n`.
- He wants real theory lessons alongside drills.
- **Recurring slip, every subject:** task values drift while typing (names, ports, file names,
  punctuation; CKAD Oct–Dec, `aie-001` 2026-12-10). Habit to push: copy values from the task
  instead of retyping, and read the expected output back before saying "done".
- **The repo is the only source of truth.** No spreadsheets, Google Drive or other external
  trackers (Krzysztof, 2026-12-10).
- **Opening a paused subject:** review its roadmap with Krzysztof first, record the decisions
  under the roadmap's Changes, polish the first stage's draft drills (`status: active`), then
  set the subject's `status: active` and note it in `status.md`.
- Doesn't overcommit: agree the daily minimum first, extras only after.
- English practice: when a recurring mistake shows up, point out one at the
  end of a reply in a single line (❌ → ✅). Not every reply, never typos.

## Housekeeping
- At the end of each quarter, write `reviews/YYYY-qN.md` from the log (trends,
  recurring weak spots, wins). Old reviews stay but are not read by default.
- Stale facts are worse than none: correct or remove them rather than
  appending contradictions.
- When rewording for brevity, **never drop dates, scores, weak spots or
  decisions**.

## Never commit
Secrets, kubeconfigs, tokens, `.env` files, heap dumps, JFR recordings or other
large binaries. See `.gitignore`. Store the *analysis* of a dump in the lab's
`findings.md` instead. Small text thread dumps are fine.
