---
subject: ai-engineering
phase: 1
order: 3
status: not-started
confidence: 1
origin: baseline
added: 2026-12-09
updated: 2026-12-09
---
# Prompting
> Prompt construction (role, context, task, format, missing context), decomposition and staged work, diagnosing a weak prompt; iterate vs restart

- **Exam guide:** D1 Task Definition and Prompting (15%)
- **Related:** [roadmap](../roadmap.md)

## Weak spots

## Wins

## Notes
- 2026-12-15 (simple-tool-calling lab): the agent called escalate before classify_issue and passed its own summary + guessed urgency, because the workflow existed only in his head. Fix: steps written in the system prompt and the tool description, both saying "first" and "verbatim". Rules learned: brief it like a new colleague, give the why, say what to do instead, keep prompt and tool descriptions consistent, the model infers *which* tool but not *when* or *with what*. Few-shot examples go where label boundaries are fuzzy; never reuse test cases as examples. Evals: dataset + grader + metric, ablation (no prompt → zero-shot → few-shot), one change at a time, rerun everything.

## Labs
