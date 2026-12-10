# NeetCode solutions
> Every DSA problem's solution: Python first, Java on the re-solve. One file per problem and language.

- **Date:** 2026-12-10 (set up in the first DSA session)
- **Subject / topic:** `dsa` / all topics
- **Versions:** Python 3.15 via `uv`; Java: the JDK on the Mac (single-file `java X.java`)

## Layout
```
python/<topic>/<problem_slug>.py     e.g. python/arrays-hashing/contains_duplicate.py
java/<topic>/<ProblemName>.java      e.g. java/arrays-hashing/ContainsDuplicate.java
```
`<topic>` is the topic id from `subjects/dsa/topics/`. Each file starts with a comment: the
drill id, the problem link and the stated time/space complexity. Each file runs its own
small checks (asserts in `main`), so a solution is verifiable without the website.

## Run
```bash
uv run python/<topic>/<problem_slug>.py     # once the first session has run `uv init` here
java java/<topic>/<ProblemName>.java
```

## What it shows
The working solutions behind the `dsa-NNN` drills; attempts and grades live in the log.

## Outcome
(filled in as topics reach `solid`)
