---
paths:
  - "docs/plan-*.md"
  - "docs/brief-*.md"
  - "CHANGELOG.md"
  - ".github/**"
  - ".gitlab-ci.yml"
---

# Workflow · brief, plan, git, review, CI

A name says that a rule exists, not what it asks for. Before a change that one
of these names touches, read that rule in `docs/workflow.md`. Here are the
names, so it is visible what exists:

- Code does not start until the brief is done
- The design is drawn before the plan if the capability spans more than one
  module or adds a load-bearing node
- The plan is written before the code and reviewed from three angles, not
  three times
- A branch lives briefly; a commit does one thing
- One wrong step costs the whole day's work when there is nothing to return to
  · a commit at every green step
- A rewritten history takes away the way back
- Two executors in one directory overwrite each other's work
- The next session starts from guesses when the state of the work lives in a
  conversation · the progress log
- A commit is not done until it is pushed
- Green CI is the condition for merging
- Nobody can say what is running or what has changed since · the project's
  version
- An unreviewed change carries its author's blind spot into the main branch
- The check is proportionate to the edit's weight
- A review with no findings is either honest or blind — a fake tells which
- The report names what was checked, not what was inferred
- Fix the class, not the case
- A review applies to a version of the code, not to the code
- Every fix has a test that failed
