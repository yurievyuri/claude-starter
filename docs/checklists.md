# Checklists

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

**Step zero** — without it half the items below cannot be done: linters,
types and the DBMS container are only named for a concrete stack.

- [ ] the stack is chosen: language, DBMS, environment; versions checked at
      the source on the day of choice ("DRY, YAGNI and ready-made solutions")
- [ ] `docs/adr/0001-*.md`: stack, versions, date of the check
      ("documentation")
- [ ] `docs/stacks.md` collapsed to the columns you use ("how to read this for
      your stack")
- [ ] `docs/findings.md` created: the keeper by name, the first dates of the
      calendar ("documentation")

**Before the first line** — six items, half a day; without them the code is
born wrong, everything else waits:

- [ ] modules with inward dependencies; a violation fails the check before merge ("architecture")
- [ ] Composition Root is the only place of assembly ("architecture")
- [ ] clone + one command = working environment; the command and how to run the tests are in `README.md` ("one capability", "documentation")
- [ ] configuration from the environment, validation at startup, a sample file ("configuration")
- [ ] linters + types in CI; red blocks the merge; the host forbids force pushes and squashing ("workflow")
- [ ] the first test written red and seen red: the service starts and answers ("tests")

**Before the first capability** — the first product feature, when there is
something to do, not just something to do it with:

- [ ] brief and plan written down; the plan reviewed from three angles ("workflow")
- [ ] `docs/structure.md` and `docs/capabilities.md` exist and are checked
      by a script ("one capability"); `docs/prior-art.md` per capability
- [ ] logger through the standard interface + `correlation_id`; metrics port ("observability")
- [ ] `Notifier` "to the log" + `Alerting` in the chain ("observability")
- [ ] ADR on the identifier format — before the first migration ("database")
- [ ] ephemeral CI database: the same DBMS, the same version, migrations from scratch ("database")
- [ ] presenter and the first channel adapter; direct printing forbidden by a linter ("output")
- [ ] validation package wired in; the first DTO with declarative rules ("model and data")
- [ ] `Settings` port; nothing mutable on disk ("configuration")
- [ ] secrets checked before sending; security headers by test; cookies and CSRF if there is a browser client ("security")

**Before the first user** — before the data becomes someone else's. If the
first user arrives together with the first deploy, the stages merge and this
one is done first. A stage is the latest moment: "from day one" in a rule
means from the first code of that kind — the first table, the first screen,
the first route — and a rule's own earlier trigger wins:

- [ ] `users` + `identities` (uniqueness by provider pair); owner in every
      table that holds users' data ("users")
- [ ] `admin`/`user` role in the schema; default `user`; checked in the pass ("users")
- [ ] the pass is the only way to a resource ("model and data")
- [ ] base locale `en`; linter on strings in the interface ("language")
- [ ] "alive" and "ready" are separate routes ("observability")
- [ ] `scripts/lint-rules.py` runs in CI: links intact, tags present ("origin tags")
- [ ] the owner has decided whether reports about the rules may leave the project: "Field reports: on" or "off" in `docs/findings.md` ("documentation")

**Before the first deploy** — without this nothing can be shown outside:

- [ ] staging on the same migration chain, version check; a snapshot of the production schema once production exists ("database")
- [ ] dialogue state in the database, if there is a conversational channel; idempotency key on incoming messages ("users", "transactions")
- [ ] if there is background work — queue and events: the full port contract
      suite, the event catalogue in CI (`docs/events.md`)
- [ ] API specification and its check by a test ("documentation")
- [ ] the project's version: a tag set by CI, an entry in `CHANGELOG.md`, the number in the log and on the "ready" route ("workflow")
- [ ] backup + verified restore ("database")
- [ ] deploy rollback verified, from the second deploy on: the previous version reads and writes on the current schema ("database")
