---
name: brief
description: Run the three-round brief before any code for a new capability and write docs/brief-<capability>.md. Use when asked to build, add or design a feature and no brief for it exists yet, or when a change touches what cannot be bolted on later (module boundaries, permission model, identifier format, data schema).
---

# Brief before code

The rule is in `docs/workflow.md`: code does not start until the brief is
done. This skill is the procedure; the rules win where they differ.

## Order

Ask in three rounds. Do not start a round until the previous one is closed —
every question answered or recorded as open; an early answer changes the later
questions.

1. **Why and for whom.** The task, the consumer, what counts as done, and
   by which sign it will be visible that it went badly. The failure
   criterion is fixed here, before any plan.
2. **The shape of the world.** Entities and whether each can become plural;
   ownership and who sees what; for each entity, where the data comes from
   and who owns it (us, an external system, the user, a migration). For
   data not our own: format, volume, update frequency, the source of truth
   on mismatch, behaviour when unavailable.
3. **The shape of the solution.** Channels and consumers, module
   boundaries, identifier format, the switch (where it is, what the user
   sees when off, what happens to the data), kinds of tests, expected load
   today / in a year / at peak, the target environment and the third-party
   services it stands on.

## How to ask

- Every question has 2–4 answer options plus "other".
- For tests, propose kinds from the palette in `docs/tests.md`,
  each with the risk it removes; always include "auto-select".
- "I don't know" is an answer: record the question as open. A part that
  hangs on an open question does not start.
- Do not answer for the user and do not turn an assumption into a
  requirement. Ask.

## Before round 3

Search for ready-made solutions for the capability and record what was
found and rejected in `docs/prior-art.md`. Read `docs/capabilities.md`
first: the capability may already exist.

## Output

`docs/brief-<capability>.md`, in English: the answers by round, the open
questions marked as blocking or not, the failure criterion. No code and no
plan in this step — the plan is the `plan-review` skill.
