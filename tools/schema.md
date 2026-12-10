# Schema

> Field definitions that `cu check` enforces, plus the topic lifecycle, grades and scheduling. Read before adding a subject, topic or drill by hand. `AGENTS.md` has the working rules.

All frontmatter is flat: `key: value`, numbers bare, lists inline as `[a, b]`. Dates are `YYYY-MM-DD`; log timestamps are ISO with offset (`2027-02-03T07:42+01:00`, Europe/Warsaw).

## Subject: `subjects/<id>/subject.md`
| Field | Values |
|---|---|
| `id` | same as the folder name, lowercase-hyphenated |
| `code` | 2–5 lowercase letters/digits, unique; prefix of drill ids (`jcc`) |
| `title` | display name |
| `status` | `active` (in the plans; `cu pick` includes it) · `paused` (visible, not picked; opens through the gate in `AGENTS.md`) · `done` |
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

Topic lifecycle (`status`):
- `not-started`: no session on it yet. Its new drills stay out of `cu pick` (except with `--new`).
- `learning`: set at the start of the first session on the topic (model and first drills).
- `practising`: the model is understood; its drills are being worked and reviewed.
- `solid`: the exit check (if the topic has one) is passed and its drills mostly pass at box 3 or higher.
- `dropped`: removed from the path; record why in the roadmap's Changes.

`confidence` is separate: how well Krzysztof could do it now (see the scale above).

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
| `status` | `active` · `retired` (kept for history, not picked or logged) · `draft` (imported from the Oct 2026 plans, not polished yet: `cu pick` skips it and `cu log` refuses it; when its stage opens, write Constraints, Done when, Vary it and Claude notes, then set `active`) |
| `legacy` | optional: the drill's original id in the Oct 2026 plans (e.g. `J1.1`) |

Required body sections (not for drafts): `## Task`, `## Done when`, `## Vary it`. Also used: `## Constraints`, `## Claude notes (spoilers)`. `cu drill new` writes the template with placeholders; `cu check` fails until they are replaced.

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

## Scheduling (Leitner boxes, computed from the log)
- Boxes 0–6, due after 0 · 1 · 3 · 7 · 16 · 35 · 60 days from the last attempt.
- `fail` → box 0 (due next session) · `hard` → same box · `pass` → +1 · `easy` → +2.
- Two passes at box 6 → mastered (leaves the queue; `cu pick --all` shows it).
- A drill never attempted is *new*: offered after due drills when its topic is `learning` or `practising` (or with `--new`).
- Due score: overdue days × 2 + fails in the last 30 days × 3 + 5 if in box 0 + subject weight.
- `cu pick` only offers `active` drills, and leaves out subjects that aren't `active` unless `--subject` names them.
- A re-solve in another language (e.g. DSA in Java after Python) is a normal attempt, logged with `--variant`.
