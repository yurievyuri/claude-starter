---
paths:
  - "migrations/**"
  - "src/**/Infrastructure/**"
---

# Database · Repository, ORM, migrations

A name says that a rule exists, not what it asks for. Before a change that one
of these names touches, read that rule in `docs/database.md`. Here are the
names, so it is visible what exists:

- The database is an infrastructure detail, not the centre of the system
- An ORM is adopted but not allowed past infrastructure
- A transaction is the boundary of a use case, not of a query
- A connection comes from the pool and is always returned
- Database failure is an expected state
- Parameterised queries only
- The schema changes by migrations, forward and one at a time
- There are three database environments, each with its own name
- A backup never restored from is not a backup
- Tests work with the real DBMS
- N+1 is caught by a test, not by eye
- A relation is held by an identifier, not by text that will one day be
  rewritten
- An externally visible identifier is not enumerable
- Time and money are not `float` and not "server time"
- Time zone is a display property, but it must be known
