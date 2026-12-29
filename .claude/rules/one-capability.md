---
paths:
  - "src/**"
  - "bootstrap/**"
---

# One capability, one place · SRP at the system level

A name says that a rule exists, not what it asks for. Before a change that one
of these names touches, read that rule in `docs/one-capability.md`. Here are
the names, so it is visible what exists:

- A capability lives in exactly one place, and it has a name
- The check is automatic
- A capability nobody can find gets written twice · the capability registry
- A document describing code is checked against the code or deleted
- A module is a vertical feature, not a layer
- The project tree is predictable: the path name tells what is inside
- The project is self-contained: everything of it is inside its directory
- Work does not leave the project directory without asking
- A module does not reach inside another module
- An extension is a new implementation, not a new branch · OCP
- State is not in the process
- Heavy work goes to a background job, reaction to a fact goes through an
  event; the rules for both are in `docs/events.md`
