---
paths:
  - "openapi*"
  - "src/**/Presentation/**"
---

# External contract · API, versioning

A name says that a rule exists, not what it asks for. Before a change that one
of these names touches, read that rule in `docs/api-contract.md`. Here are the
names, so it is visible what exists:

- Compatibility is broken explicitly and in advance
- A failure is part of the contract
- Compatibility is checked by a test
- Limits are declared
- Load numbers are named before, not after, the first failure
