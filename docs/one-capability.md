# 2. One capability, one place · SRP at the system level

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

The names of these rules are in `.claude/rules/one-capability.md`: Claude Code
loads that list when it opens such code. What the tags `[verified]`,
`[inherited]` and `[taken on faith]` mean is in `docs/rules.md`. A section
named in quotes is found by the map in the root file; "appendix, item N" is in
`docs/origins.md`.

A rule about growth: so that a year from now adding a feature costs the same
as it does today.

**A capability lives in exactly one place, and it has a name.** `[inherited]`
Logging, notification, output, mail, input parsing, permission checks, time,
external API, cache, queue — each has one entry point per system. The word also
names a product feature (orders, billing): the one-place rule holds for both,
while a switch ("configuration") is for product features only, and a brief
and a plan ("workflow") are for product features and for what cannot be
bolted on later. A second piece of code doing the same thing is not
duplicated lines but a **duplicated decision**: they get fixed one at a time,
and one day the wrong one gets fixed. Signs of sprawl (any one is enough): the
same thing is done two ways; an edit makes you ask "where else is it done like
this?" ("workflow"); a new developer can add a feature without learning about
the mechanism; the mechanism can be left unwired ("architecture").

**The check is automatic:** a direct SDK call bypassing our own entry point is
forbidden by a linter, like printing past the logger ("observability").

**A capability nobody can find gets written twice · the capability
registry.** `[taken on faith]` It is `docs/capabilities.md`:
capability → port → implementation → wiring point; a product feature has
its line too: feature → module → entry use cases → switch. It is read
**before** writing new code; added a capability — added a line.

**A document describing code is checked against the code or deleted.**
`[taken on faith]` A stale registry is worse than a missing one: a missing one
makes you look at the code, a stale one gets believed. Discipline does not work
here — `structure.md` lies from the day someone creates a folder. So every such
document has a verification script in CI: `structure.md` against the directory
tree, `capabilities.md` against the declared ports and wiring points, and a
product feature's line against its module folder and its switch; a mismatch
fails the build, a module folder without a line too. A document nobody wrote a
check for is deleted from `docs/`, not kept "until someone gets to it".
**Limit:** this is for documents that mirror the code one to one — the
structure, the registry, the event catalogue, the API specification;
`architecture.md` and ADRs record intent and are reviewed, not diffed.

**A module is a vertical feature, not a layer.** `[taken on faith]`
`Orders/`, `Billing/` — each with its own domain, use cases, adapters;
`Shared/` grows slowly. Horizontal slicing (`controllers/`, `models/`) scales
up to the first dozen features.

**The project tree is predictable: the path name tells what is inside.**
`[taken on faith]` The canon is `docs/structure.md`, one per project; bring
folder names to your language's convention:

```
src/
  Shared/            common core: types, ports, errors
  Orders/            module = feature; always the same four inside:
    Domain/            entities, rules, repository interfaces; no framework
    Application/       use cases, ports to the outside; no HTTP, no SQL
    Infrastructure/    adapters: repositories, clients, queue
    Presentation/      controllers, presenters, response schemas
bootstrap/           the Composition Root: assembly and wiring, nothing else
config/              bootstrap settings, no secrets ("configuration")
migrations/          one at a time, forward only ("database")
resources/lang/      language files ("language")
tests/               mirrors src/ one to one, plus two folders:
  Contract/            contract suites: ports, the pass, values ("tests")
  Acceptance/          the outer test of each capability ("tests")
docs/                decisions, structure, measurements ("documentation")
```

- tests sit at the same path as the source, otherwise uncovered code is not
  visible to the eye;
- **a folder for everything is forbidden:** `utils/`, `helpers/`, `common/`
  — a place for what nobody found a name for; no name found — the capability
  was not understood;
- file name = name of the type inside, one per file;
- folder placement and dependencies are checked by the architecture linter in
  CI ("workflow").

**The project is self-contained: everything of it is inside its directory.**
`[taken on faith]` Cloned, ran one command — it works; deleted the directory —
no traces on the machine. *In a cloud environment "no traces" refers to the
machine, not the provider account: that is covered by the infrastructure
description ("configuration").* Dependencies and tools are local, with a lock
file; tool settings live in the repository, not in someone's editor; language
and DBMS versions are declared in a file; paths are relative only; working
directories are inside and in `.gitignore`. Whatever is spread across the system
lives in the head of the person who spread it, and CI and the production server
must get the same thing with no verbal additions. **Checked by:** CI runs the
README's command in a clean container, up to the health route. *Caveat: this is
about what belongs to the repository. Mutable application data lives in the
database and object storage ("configuration"); the project directory on a
production machine is read-only.*

**Work does not leave the project directory without asking.** `[taken on faith]`
The rule above is about artifacts; this one is about the hand, human or model:
builds, drafts, temporary files, caches, run output are written inside the
directory and into `.gitignore`, not to `/tmp`, the home directory or
system-wide paths. What is written outside is not deleted with the project, is
not reproduced for a second executor and is not visible in the diff — that is,
it keeps living in the head of whoever created it. **Going outside is possible,
but only explicitly:** a global install, editing someone else's config, writing
to system directories and any change to other repositories or reading of private
ones — with the need named and a human's permission **before** the action, not a
message after; in doubt, ask. Separately: other people's uncommitted changes and
the contents of `stash` are not yours to move (`docs/practices.md`). **Checked
by:** a run in a throwaway container with no writes outside the working
directory; anything that escapes fails instead of being written silently.

**A module does not reach inside another module.** `[taken on faith]`
Communication goes through a declared interface or an event; never through
another module's repository, table or internal types. Checked by package
dependencies ("architecture"). This is also the condition for extracting a
module into a separate service without rewriting it.

**An extension is a new implementation, not a new branch · OCP.** `[inherited]`
A second payment gateway, a second channel, a second report format — an
implementation gets registered, the entry point finds it on its own. An
addition that requires editing a `switch` in the centre means the centre has
become the bottleneck.

**State is not in the process.** `[taken on faith]` Sessions, cache — the
settings cache too, unless it is local with a short TTL ("configuration") — rate
counters, idempotency keys, the queue — in external storage; otherwise a second
instance of the service breaks behaviour, and that is discovered under
production load. **Two checks:** a linter forbids mutable module-level state —
it catches what never got a port at all; the port contract suite runs on two
connections — what was written through one is visible through the other
("tests"). The second without the first would only test those who already did it
right. A schedule is the same kind of state: a cron run is one per all
instances, fixed by the queue port contract suite (`docs/events.md`).

**Heavy work goes to a background job, reaction to a fact goes through an
event; the rules for both are in `docs/events.md`.** `[taken on faith]` The
consumer's response does not wait for mail or for an external API whose result
it does not need; "before" and "during" live in one seam of the use case, not
in per-method hooks. The names are in `.claude/rules/events.md`.
