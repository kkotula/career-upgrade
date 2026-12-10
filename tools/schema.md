# Schema

> Field definitions that `cu check` enforces, plus the grading and scheduling rules. Read before adding a subject, topic or drill by hand.

All frontmatter is flat: `key: value`, numbers bare, lists inline as `[a, b]`. Dates are `YYYY-MM-DD`; log timestamps are ISO with offset (`2027-02-03T07:42+01:00`, Europe/Warsaw).

## Subject: `subjects/<id>/subject.md`
| Field | Values |
|---|---|
| `id` | same as the folder name, lowercase-hyphenated |
| `code` | 2–5 lowercase letters/digits, unique; prefix of drill ids (`jcc`) |
| `title` | display name |
| `status` | `active` · `paused` · `done` |
| `weight` | 1–5; priority in the global queue |
| `started` | date |
| `deadline` | date or `none` |
| `tags` | allowed drill tags, e.g. `[composition, memory-model]` |

## Topic: `subjects/<s>/topics/<topic>.md`
The file name is the topic id. Refer to a topic as `<subject>/<topic>`.

| Field | Values |
|---|---|
| `subject` | subject id |
| `phase`, `order` | numbers; position on the path |
| `status` | `not-started` · `learning` · `practising` · `solid` · `dropped` |
| `confidence` | 1 never seen it · 2 recognise it · 3 can do it with docs · 4 without docs · 5 could teach it |
| `origin` | `baseline` · `added` · `split:<topic>` |
| `added` | date the topic joined the path |
| `updated` | date of the last status/confidence change (set by `cu`) |

`status` and `confidence` change only through `cu topic set`, which also logs the change. `cu check` fails if the frontmatter and the log disagree.

## Drill: `subjects/<s>/drills/<id>.md`
Create with `cu drill new`; ids are `<code>-NNN`, never reused. Retire (`status: retired`), never delete.

| Field | Values |
|---|---|
| `id` | `<code>-NNN`, same as the file name |
| `subject`, `topic` | must exist |
| `kind` | `build` (reach a goal) · `fix` (break-it / repair) · `recall` (short Q&A) · `explain` (teach it back) · `code` (algorithm/code task) · `design` (system design) |
| `minutes` | target for the timed part (predictions are untimed) |
| `level` | 1 warm-up · 2 core · 3 exam/interview grade |
| `tags` | subset of the subject's `tags` |
| `created` | date |
| `status` | `active` · `retired` · `draft` (migrated from the old vault, not polished yet: no Done when / Vary it; `pick` skips it; polish when its stage opens, then set `active`) |

Required body sections: `## Task`, `## Done when`, `## Vary it`. Also used: `## Constraints`, `## Claude notes (spoilers)`.

## Log: `data/log.jsonl`
One JSON object per line, append-only, written only by `cu`.

| type | fields |
|---|---|
| `attempt` | `ts`, `drill`, `result`, `min`, optional `hints`, `variant`, `note` |
| `topic` | `ts`, `topic` (`subject/topic`), `status` and/or `confidence` |
| `session` | `ts`, `subject`, `min`, optional `note` |

## Grades
| Grade | Meaning |
|---|---|
| `fail` | didn't finish, or needed the solution |
| `hard` | finished, but with a hint or over the target time |
| `pass` | finished within target, no hints |
| `easy` | well under target; repeating it soon would be a waste |

Claude proposes the grade; Krzysztof confirms.

Drills of a subject whose `status` is not `active` are left out of `cu pick` unless `--subject` names it.

## Scheduling (Leitner boxes, computed from the log)
- Boxes 0–6, due after 0 · 1 · 3 · 7 · 16 · 35 · 60 days from the last attempt.
- `fail` → box 0 (due next session) · `hard` → same box · `pass` → +1 · `easy` → +2.
- Two passes at box 6 → mastered (leaves the queue; `cu pick --all` shows it).
- A drill never attempted is *new*: offered after due drills when its topic is `learning` or `practising` (or with `--new`).
- Due score: overdue days × 2 + fails in the last 30 days × 3 + 5 if in box 0 + subject weight.
