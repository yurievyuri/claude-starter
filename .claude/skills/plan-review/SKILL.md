---
name: plan-review
description: Write docs/plan-<capability>.md from a finished brief and get it reviewed from three angles before code. Use after the brief is closed, or when asked to review an existing plan.
---

# Plan, then three angles

The rule is in `docs/workflow.md`. The rules win where this procedure and
the rules differ.

## Write the plan

`docs/plan-<capability>.md`, in English:

- the order of parts; each part has a **closing criterion** and the kinds
  of tests chosen for its risk;
- irreversible decisions, listed separately;
- the switch, in the first part;
- which facts (events) the capability produces;
- for a capability with several surfaces, a table "surface × application
  state": what may be shown where;
- if the capability spans more than one module or adds a load-bearing node,
  a one-page design in `docs/architecture.md`: components, ports, data
  flow, transaction boundaries, behaviour when each node fails;
- a section "Progress": under a heading for each part — its state, "now", and
  "tried and dropped". It starts with every part "not started".

## Review — by angle, not by count

The author of a plan does not review it. You wrote it, so none of the three
angles is yours to run in this conversation.

1. **Against the brief** — every question is closed or named as blocking.
   Run it in a separate context that did not see the plan being written
   (a subagent given only the brief and the plan), or hand it to a person.
2. **Against the rules, cold** — run `scripts/cold-review.sh full <capability>`. Do
   not read the package yourself and do not answer the reviewer's
   questions. Which rules the plan violates; each violation is removed or
   recorded in `docs/non-compliance.md`.
3. **As the adversary** — what cannot be bolted on later, what costs more
   than it looks, where else this shape occurs. Separate context again.

Record each review in the plan file: who or what ran it, the findings, what
changed. Record every finding, the rejected ones too; the count of empty reviews
takes only those that changed the plan. A change of decisions, order or criteria
after review is reviewed again, the edit included; adding progress, review
traces, red failures and mutants is not such a change.

## Report

Say which angles actually ran and which did not. If no separate context or
person was available, say the plan is unreviewed — do not substitute your
own reading and call it a review.
