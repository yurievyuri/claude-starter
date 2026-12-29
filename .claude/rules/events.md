---
paths:
  - "bootstrap/**"
  - "src/**/Application/**"
  - "src/**/Infrastructure/**"
---

# Events and jobs · dispatcher, subscriber, queue, outbox

A name says that a rule exists, not what it asks for. Before a change that one
of these names touches, read that rule in `docs/events.md`. Here are the
names, so it is visible what exists:

- All three live in one seam, not in every method
- "Before" can forbid, "after" cannot
- An event is a fact, not a command; a job is a command, not an event
- An aggregate state transition is an event
- Events and jobs leave after commit, by one path
- Who subscribes to what is visible in one command; the catalogue comes from
  the registry
- Subscribers depend neither on order nor on each other
- An event chain is finite
- One subscriber's failure is not the others' failure
- Retry limit and dead-letter; a poisoned job does not block the queue
- The payload carries a version and identifiers, not a snapshot
- Expired leases duplicate work and hung jobs exhaust workers
- Worker shutdown returns the job
- Interactive work does not wait for bulk work
