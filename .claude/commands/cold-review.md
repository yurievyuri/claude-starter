---
description: Run a cold review in a fresh headless context (never in this session)
argument-hint: full|min [feature]
allowed-tools: Bash(scripts/cold-review.sh:*)
disable-model-invocation: true
---

Run `scripts/cold-review.sh $ARGUMENTS` and show its output verbatim.

Do NOT review the package yourself and do NOT answer the reviewer's
questions: this session carries project history, so its reading is warm by
definition — the entire point of the script is the fresh `claude -p`
context. Do not summarize findings away and do not decide which ones to
accept.

After the run, remind the operator:
- curate findings into docs/cold-review-log.md, marking the mode and
  `reviewer: model` — model numbers and human numbers are not comparable;
- numbers are comparable only within the same mode (`full` measures the
  artifact set's coherence, `min` measures the subject's self-sufficiency);
- the fix / reject-with-reason verdict stays human.
