---
paths:
  - "src/**/Application/**"
  - "src/**/Presentation/**"
  - "src/**/Domain/**"
  - "migrations/**"
---

# Users, sessions, channels · identity, RBAC

A name says that a rule exists, not what it asks for. Before a change that one
of these names touches, read that rule in `docs/users.md`. Here are the names,
so it is visible what exists:

- One identity, many channels
- There are many users from day one, and a user has a role
- Multi-tenancy is in the schema, not added later
- Authorisation on every access, not at session login
- A dialogue session is state in the database
- Concurrent calls by one user double the state · the per-user queue
- Flood is suppressed at the entrance, before the queue
- Support is a role in the system, not access to the database
