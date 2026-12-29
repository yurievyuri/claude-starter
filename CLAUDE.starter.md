# How we work here

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).
Questions about the rules and proposed edits go there too.*

This file loads in every session, so it holds only what every session needs:
the rules that are broken first, and a map of the rest. Each rule has its full
text in `docs/`, with its check, its limit and its origin; where this file and
`docs/` differ, `docs/` is right. How to bring the project up and run its tests
is in `README.md`.

**A name is not the rule.** It says that a rule exists, not what it asks for.
Before a change that a rule's name touches, read that rule in its file. The
names for the code at hand arrive by themselves from `.claude/rules/` when a
file is opened; if none arrived, go by the map below.

## Before writing code

- **Code does not start until the brief is done.** A new capability starts with
  the `brief` skill, then `plan-review`. A fix or a small edit needs neither,
  unless it touches what cannot be bolted on later (`docs/workflow.md`).
- **The next session starts from guesses when the state of the work lives in a
  conversation.** Read "Progress" in the capability's `docs/plan-*.md` and
  compare it with `git log` and `git status`: where they differ, git is right.
  Update it in the same commit as the step (`docs/workflow.md`).
- **A capability nobody can find gets written twice.** Read
  `docs/capabilities.md` before new code, add a line with a new capability
  (`docs/one-capability.md`).
- **Look for a ready-made solution first, and only then write your own.** Then
  only what the task needs now (`docs/ready-made.md`).

## While writing

- **Everything produced while working is in English**, whatever language the
  conversation is in (`docs/language.md`).
- **Work does not leave the project directory without asking.** Temporary files
  too; other people's uncommitted changes are not yours to move
  (`docs/one-capability.md`).
- **Red before green, and the red must be seen.** The test fails before the code
  exists (`docs/tests.md`).
- **One wrong step costs the whole day's work when there is nothing to return
  to.** Commit and push at every green step; a failed step is thrown away, not
  patched (`docs/workflow.md`).
- **A rewritten history takes away the way back.** No amend, rebase or force
  push of what is pushed; a mistake is undone by `git revert`
  (`docs/workflow.md`).
- **A module boundary is held by a check, not by an agreement.** Dependencies
  point inward: the domain sees no framework, database, HTTP or SDK
  (`docs/architecture-rules.md`).
- **A module does not reach inside another module.** Only through a declared
  interface or an event (`docs/one-capability.md`).
- **A pass: one entry check instead of copies per use case.** A resource is
  obtained only through the pass; "not yours" answers like "no such thing"
  (`docs/model.md`).
- **Everything that comes from outside is untrusted.** Validated once, at the
  boundary, into a DTO (`docs/security.md`).
- **A change consists of all its parts or of none.** One use case, one
  transaction, no network call inside it (`docs/transactions.md`).
- **The external step.** A charge, a shipment, anything that cannot be undone,
  is never called from a request (`docs/events.md`).
- **Not a single user-visible string in code.** Only a key of a language file
  (`docs/language.md`).
- **Nothing prints on its own.** Output goes through a presenter, a log line
  through the logger (`docs/presentation.md`).
- **Secrets come only from the environment or a secret store.** Never into code,
  a commit, a log or a prompt (`docs/configuration.md`).

## Before saying "done"

- **A part is closed before moving to the next.** The `close-part` skill lists
  what that takes (`docs/tests.md`).
- **Green gates do not replace a live run.** Run it through its own channel and
  look at the state afterwards (`docs/tests.md`).
- **Fix the class, not the case.** Where else does this shape occur?
  (`docs/workflow.md`)
- **A contract does not count as changed until the document is changed.**
  (`docs/documentation.md`)
- **The report names what was checked, not what was inferred.** A gate that was
  not run is not claimed; the residual risk is named (`docs/workflow.md`).
- **The check is proportionate to the edit's weight.** An edit with no
  executable code needs no test run (`docs/workflow.md`).

## The map

The rules refer to each other by the name of a section, in quotes and brackets.
This is where each name leads. "Origin tags" and "header" lead to
`docs/rules.md`, "appendix" to `docs/origins.md`.

| section | file | read it before you touch |
|---|---|---|
| 0 · "language" | `docs/language.md` | a text that a person will see |
| 1 · "architecture" | `docs/architecture-rules.md` | a module, a port, an adapter, a third-party service |
| 2 · "one capability" | `docs/one-capability.md` | a new capability, a folder, state that outlives a request |
| `docs/events.md` | `docs/events.md` | an event, a job, a queue, a schedule, a call that cannot be undone |
| 3 · "model and data" | `docs/model.md` | an entity, a value, a DTO, validation, access to a resource |
| 4 · "transactions" | `docs/transactions.md` | a write, a retry, an external call |
| 5 · "database" | `docs/database.md` | a migration, a query, an identifier, money, time |
| 6 · "observability" | `docs/observability.md` | logs, metrics, notifications, health routes |
| 7 · "output" | `docs/presentation.md` | anything a channel shows |
| 8 · "OOP" | `docs/oop.md` | a class, a hierarchy, a `switch` on a type |
| 9 · "DRY, YAGNI and ready-made solutions" | `docs/ready-made.md` | a dependency, code written ahead |
| 10 · "tests" | `docs/tests.md` | a test, the closing of a part |
| 11 · "configuration" | `docs/configuration.md` | a setting, a secret, a switch, the infrastructure |
| 12 · "security" | `docs/security.md` | input, login, files, anything a stranger can reach |
| 13 · "users" | `docs/users.md` | identity, roles, tenants, dialogues, rate limits |
| 14 · "external contract" | `docs/api-contract.md` | a route, a field, an error code, a limit |
| 15 · "workflow" | `docs/workflow.md` | a brief, a plan, a branch, a review, a release |
| 16 · "documentation" | `docs/documentation.md` | a document, an ADR; holds the table of all files |
| 17 · "debt" | `docs/debt.md` | something put off on purpose |
| 18 · "measurements" | `docs/measurements.md` | a number, an experiment |
| "checklists" | `docs/checklists.md` | the first line, capability, user, deploy: the first open box is the next step |
| "non-compliance table" | `docs/non-compliance.md` | a rule you are about to break on purpose |

`docs/stacks.md` names the tool for each check in this project's language.
`docs/rules.md` says how a rule is added, tagged and deleted, and what the words
*pass*, *core*, *milestone* and *consumer* mean here.
