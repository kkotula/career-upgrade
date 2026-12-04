# AGENTS.md: how this repo works

This repo is the **learning state** for Krzysztof's career upgrade. It is written
for an LLM reader first. Krzysztof rarely reads the files directly; he talks to
Claude, and Claude reads and updates them. Accuracy and consistency matter more
than prose.

It records what *only this repo can know*: what was covered, how well it stuck,
weak spots, wins, drills, decisions and plans. It does **not** re-explain
general knowledge (no textbook notes on what a Deployment is).

## Start of every session
1. Read this file and `status.md`.
2. Open only what the session needs: the subject's `_overview.md`, then the
   relevant topic file(s).
3. Do not crawl the whole repo.

## End of every session
Update, in this order:
1. The topic file(s): weak spots, wins, notes, drill bank.
2. The subject's `_overview.md` table (status, confidence, last practised).
3. This month's drill log in `drills/YYYY-MM.md`, if any drill or quiz happened.
4. `status.md`, if focus, deadlines or next steps changed.

Then show Krzysztof a summary of the changes (`git diff --stat` plus the
key edits) and **wait for his OK before committing**. Never commit unasked.

## Layout
```
AGENTS.md            this file: the map and the rules
status.md            one page: current focus, deadlines, next steps
_templates/          skeletons; copy, never edit in place
subjects/<subject>/
  _overview.md       table of topics with status and confidence
  <topic>.md         state for one topic
  labs/YYYY-MM-<slug>/  runnable evidence (code, manifests, findings)
drills/YYYY-MM.md    dated log of every drill/quiz, append-only
reviews/YYYY-qN.md   quarterly roll-ups of drill logs and progress
stories/<slug>.md    interview stories (problem, action, result)
```

## Conventions
- **One fact, one place.** Weak spots live in the topic file. `_overview.md`
  only summarises. Link instead of copying: `[[subjects/ckad/networking]]`
  or a relative markdown link.
- **Dates:** ISO `YYYY-MM-DD` on anything that changes.
- **Confidence scale (1–5):** 1 = never seen it, 2 = recognise it,
  3 = can do it with docs, 4 = can do it without docs, 5 = could teach it.
- **Status values:** `not-started`, `learning`, `practising`, `solid`.
- **File names:** lowercase, hyphenated, descriptive (`network-policies.md`,
  not `notes-3.md`). Subject folders likewise (`ckad`, `java-concurrency`).
- **Summary line:** every topic, lab and story file starts with a one-line
  `> summary` under the title, so a reader can decide whether to open the rest.
- **Cross-subject topics** (e.g. JVM memory inside a pod) live in one subject
  and are linked from the other.

## Adding things
- New subject: copy `_templates/subject-overview.md` to
  `subjects/<subject>/_overview.md`.
- New topic: copy `_templates/topic.md` and add a row to the subject overview.
- New lab: copy `_templates/lab-README.md` to
  `subjects/<subject>/labs/YYYY-MM-<slug>/README.md`. Each lab is
  self-contained: its own `pom.xml` / `go.mod` / manifests, pinned versions,
  and a single run command (or `run.sh` / `Makefile`).
- New month of drills: copy `_templates/drill-log.md` to `drills/YYYY-MM.md`.
- New story: copy `_templates/story.md` to `stories/<slug>.md`.

## Drills
- Each topic file keeps a **drill bank**: reusable questions with short
  answers. Quizzes draw from it, favouring weak spots and topics not practised
  recently (spaced repetition).
- Every drill or quiz is logged in `drills/YYYY-MM.md`.
- If a topic's drill bank passes ~30 questions, move it to
  `<topic>.drills.md` next to the topic file.

## Housekeeping
- At the end of each quarter, roll the drill logs into `reviews/YYYY-qN.md`
  (trends, recurring weak spots, wins). Old monthly logs stay but are not read
  by default.
- Stale facts are worse than none: correct or remove them rather than
  appending contradictions.
- When rewording for brevity, **never drop dates, scores, weak spots or
  decisions**.

## Never commit
Secrets, kubeconfigs, tokens, `.env` files, heap dumps, JFR recordings or other
large binaries. See `.gitignore`. Store the *analysis* of a dump in the lab's
`findings.md` instead. Small text thread dumps are fine.
