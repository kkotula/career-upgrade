# Career upgrade

My learning repo: what I'm studying, how well it sticks, and what's next.
Claude does most of the reading and writing here; this page is for me.

## Every session
1. Open a **new chat** in the claude.ai project *Career Upgrade* (or Claude Code in this folder).
2. Say what you want, e.g. *"Morning session: today's Block A"* or *"15 minutes, a Python drill"*.
3. Claude reads the rules and today's plan, gives you the task, and records the results.
4. At the end, Claude shows the changes and asks before committing.
   The first commit in each chat asks you to allow file deletion (git needs it for its lock files).
5. Push yourself (Claude can't, there's no SSH key in its shell):
   `git -C /Users/k/career-upgrade push`

## The daily rhythm
- **Block A** (morning): the new topic from this week's plan. Done = the day counts.
- **Block B** (evening or right after): reviews, plus the parallel track (now: NeetCode in Python, Java on the re-solve).
- Minimum 30 min, cap 180 min. Missed a day? Do the minimum next time, never catch up.
- **Sunday:** 15-min weekly review with Claude; it writes next week's plan.

## Where things are
| Want to know… | Look at |
|---|---|
| My goals, focus, deadlines, exam dates, decisions | `status.md` |
| This week's plan | `plans/` (newest file) |
| A subject's path and progress | `subjects/<subject>/roadmap.md`, `topics/` |
| My code | `subjects/<subject>/labs/` |
| Every attempt and study block (written by `cu`) | `data/log.jsonl` |
| Official exam guides, job-market notes, project ideas | `reference/` |
| How the repo works (for Claude, detailed) | `AGENTS.md`, `tools/schema.md` |

## Handy commands (run from `/Users/k/career-upgrade`)
- `python3 tools/cu.py pick` — what's due to practise now (`--subject`, `--minutes 15`, `--most-failed`)
- `python3 tools/cu.py show <drill-id>` — one drill and its history
- `python3 tools/cu.py check` — is the data consistent?
- `git -C /Users/k/career-upgrade push` — publish the commits to GitHub
