---
paths:
  - "tests/**"
---

# Tests · TDD, choice of kind by risk, mutation testing

A name says that a rule exists, not what it asks for. Before a change that one
of these names touches, read that rule in `docs/tests.md`. Here are the names,
so it is visible what exists:

- Red before green, and the red must be seen
- The kind of test is chosen by risk, not by ritual
- Levels are written outside-in; mutations are run, not written
- A part is closed before moving to the next
- Green gates do not replace a live run
- Tests are checked by mutation, not by coverage
- Stubs for logic, the live system for assumptions
- A concurrency test is checked by breaking it
- "No tests here" applies to an experiment, not to a rule
- A test is no place for randomness
