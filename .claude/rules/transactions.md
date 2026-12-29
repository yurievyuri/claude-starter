---
paths:
  - "src/**/Application/**"
  - "src/**/Infrastructure/**"
---

# Transactions · Unit of Work

A name says that a rule exists, not what it asks for. Before a change that one
of these names touches, read that rule in `docs/transactions.md`. Here are the
names, so it is visible what exists:

- A change consists of all its parts or of none
- An external system without rollback is a separate conversation
- A part of the change handed to the caller on their word of honour is the
  same violation
- A retry must not double · idempotency
