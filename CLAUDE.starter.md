# How we work here

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).
Questions about the rules and proposed edits go there too.*

**A rule is named by the damage it prevents**; the principle it expresses comes
after the dot. A month later "follow ISP" is gone from memory, but "an
implementation must not write a stub for a method nobody will call on it"
stays.

Requirements for any rule here:

1. **named by damage** — what exactly breaks, not which principle is violated;
2. **has a check** — a linter, a test, a hook, a build. A rule that rests on
   memory does not hold;
3. **tagged with its origin** — see below. A rule without a tag is a
   **defect of the document**, not a strong rule.

## Origin tags

| tag | meaning | how to treat it |
|---|---|---|
| `[verified]` | confirmed by an incident **in the project using these rules**; entry in `docs/findings.md` | arguing is expensive — read the entry first |
| `[inherited]` | bought with a mistake on a **previous** project, not verified here | you may trust it; checking is worth it |
| `[taken on faith]` | from general practice, confirmed by nothing of ours | arguing is cheap, changing is easy |

A tag **is promoted only by an incident**: `[taken on faith]` or `[inherited]` →
`[verified]` after the incident the rule was needed for, with an entry in
`docs/findings.md`. **The entry is three lines, the same day:** date, what
broke, which rule. Essays get written later or never, and "later" here means
"never": the long form of the entry is the main reason `[verified]` stays empty
and the whole tagging mechanism becomes decoration. The reverse move also
happens: a refuted rule is rewritten, not silently deleted, and the new wording
takes the tag its own evidence supports. A tag on a whole section or file covers
every rule in it; a rule's own tag overrides it.

`docs/findings.md` is the project's dated log, in five sections: the keeper and
the calendar at the top; incidents (three lines each); deletions (one line);
revisions (the date, who ran it, the outcome per item); experiments (the format
is in `docs/measurements.md`). The starter ships without it: a project creates
it on adoption ("step zero") with the keeper — by default whoever brought the
rules in — and the first dates of the calendar. The starter's own keeper is its
author.

**A rule whose damage is no longer possible is deleted.** A refuted rule is
rewritten — that is about content; this is about the subject: the stack is
gone, the subsystem disappeared, the class of errors fell away. Deletion comes
with one line in `docs/findings.md`: what was removed and why the damage is
impossible. A file that can grow and hide but not forget always grows. **When
the weight threshold is reached (1200 lines of the root; the linter warns), the
deletion pass comes first**, before moving anything to `docs/`: moving dead
rules costs more than deleting them. The appendix "Where the rules came from"
at the end keeps the incidents of the previous project — the source of every
`[inherited]`.

A new section or rule added without a tag is unfinished work. The document
linter in CI ("workflow") is our own script, `scripts/lint-rules.py`; it walks
the root together with `docs/`. It **fails** on a reference of the form
"(appendix, item N)" to a missing item, on a name in a pointer section that has
no rule in `docs/`, and on a `[verified]` tag while `docs/findings.md` holds no
dated incident; a rule paragraph without a tag is a **warning**, because that
check is a heuristic. In the starter repository the linter itself is checked by
planted defects; `--stats` prints the counts this document cites about itself.
Only the service sections carry no tags: the whole intro block before section 0,
the checklists, the appendix, the non-compliance table and the digest
`docs/verification-without-ritual.md` — they hold no rules **about code**, only
requirements for the document itself. Nor do the **pointer sections** (5–7,
9–15, 18) and the "events and jobs" block in the "one capability" section: they
hold rule names, and the rules with their tags are in `docs/`; references like
"database" or "workflow" resolve there.

## How to read this for your stack

The rules name checks; the tools that perform them are in one table,
`docs/stacks.md` — PHP, TypeScript, Python, Rust. **Once the stack is chosen,
keep every column you use and delete the others**; another stack adds a column.
In the starter repository `scripts/adopt.sh` copies this file into a project as
`CLAUDE.md`, with `docs/`, the scripts and the skills; the same text serves
both, and until the table is collapsed it speaks of four stacks. Where the text
says "build" or "compilation", it means **any check that fails the work before
merge**: the compiler if there is one; otherwise a linter or a test in CI.

## What lives here and what does not

**This file holds only what would otherwise be done wrong.** As soon as a
rule's explanation grows longer than the rule, the explanation moves to
`docs/` ("documentation") and a line with a link stays here.

**References go by the name of a section or of a rule, not by number**
("observability", "model and data"): sections can be reordered and new ones
inserted without renumbering anything. Numbers in headings are for navigation
only. The section "Where we are not compliant right now" at the end is
mandatory reading and mandatory to fill in: a document that describes only
achievements lies.

**Some words mean one thing each.** An *ADR* is an architecture decision record,
one file per decision ("documentation"). A *consumer* is whoever calls the
system from outside: a person through a channel or a program through the API.
The *Composition Root* is the one place where the object graph is assembled. A
*milestone* is an event that must be logged ("observability"). The *pass* is the
one check of access ("model and data"). The *core* is what modules and
implementations share: policies and the contracts of ports. A check is *checked
by a fake* when a known-bad input is planted and the check must fail on it
("tests").

**A number the rules leave open is the project's.** It is written where
the rule says; where the rule names no place, in the ADR of the capability
that first needs it.

**Contents.** 0 language · 1 architecture · 2 one capability, one place ·
3 model and data · 4 transactions · 5 database · 6 observability · 7 output ·
8 OOP · 9 DRY, YAGNI and ready-made solutions · 10 tests · 11 configuration ·
12 security · 13 users and channels · 14 external contract · 15 workflow ·
16 documentation · 17 debt · 18 measurements · checklists (four stages:
line → capability → user → deploy) · appendix · non-compliance.

---

## 0. Language · English by default, i18n

**Everything produced while working is in English.** `[taken on faith]` Code,
names, comments, commits, branches, PRs, log messages, API schemas, ADRs, the
repository's working documentation (`structure.md`, `capabilities.md`,
`architecture.md`, `prior-art.md`, `runbook.md`, `brief-*.md`, `plan-*.md`, the
specification) — English. The boundary runs along the artifact, not the author:
discussed in another language — written down in English, translation is part of
the edit. Outside the rule are translations in language files, quotations of
evidence and content that appears during operation. The repository is read by
tools and by people who were not in the discussion; a mixed language gives greps
that find half the cases.

**Not a single user-visible string in code · i18n.** `[taken on faith]`
Interface texts come only through a language file and a key:
`checkout.payment.declined`, not `"Payment declined"` at the call site.

- base locale `en` — from the first screen; "we'll extract it later" means
  "never";
- the key describes the meaning (`error.session.expired`), not the text;
- **files per locale, one format per project** (`resources/lang/<locale>/`),
  locale by BCP 47 (`en`, `pt-BR`); keys are hierarchical and identical across
  locales, key order is stable, otherwise translation diffs are unreadable;
- **translation is data, not code:** no logic, no markup, no concatenation in
  values; a missing key falls back to the base locale and leaves a `warning` in
  the log with the locale and the key, rather than showing the user the key
  itself;
- assembling phrases from pieces is forbidden — another language has another
  word order; number and gender go through ICU MessageFormat/plurals;
- date, time, number, currency — formatted by locale;
- **checked by:** a linter catches a string literal headed for the interface;
  a test fails on a key missing from the base locale.

**Text boundaries are three, and they do not mix:** `[taken on faith]`
**interface** texts — in language files, in the repository; **content created
during operation** (a mailing template, a tariff description) — in the
database ("configuration"); **technical texts** (logs, developer-facing
errors, machine codes) — English and never translated at all.

---

## 1. Architecture · Clean Architecture, Hexagonal, DIP

**A module boundary is held by a check, not by an agreement.** `[inherited]`
Dependencies point inward only, and a violation **fails the work before
merge**: the compiler if the language is compiled, otherwise an architecture
linter in CI (`docs/stacks.md`).
The domain does not see the framework, the DB, HTTP, the platform SDK. An
agreement holds exactly until the first "it'll be faster to go direct here".

**Use cases take ports, not implementations · DIP.** `[inherited]`
Infrastructure does not create domain policies — otherwise one rule ends up in
three places.

**Every load-bearing node is attached through an interface · Ports & Adapters,
ACL.** `[inherited]` A load-bearing node is one whose failure stops a product
feature. Database, cache, queue, payment gateway, mail, file storage, search,
LLM, clock, identifier generator — ports; the concrete PostgreSQL/Redis/Stripe —
replaceable adapters. It is not only the vendor that changes: a major SDK
version, a tariff, an "in-memory for tests" mode.

- **the interface describes our need, not the shape of someone's SDK**;
  foreign types, codes and exceptions stay outside the boundary;
- **two implementations are proof, one is intent** (see "The second of a
  kind" below);
- **semantics are fixed by a shared contract suite** for all implementations
  ("tests");
- **switching is done by configuration in the Composition Root**; two versions
  of a node are one more adapter-decorator, not a branch in the logic;
- **do not abstract everything · YAGNI:** a port goes where the node is
  external, replaceable or in the way of tests.

**A load-bearing third-party service is a co-owner of the system, not a
detail.** `[taken on faith]` *Applies if a capability stands on someone else's
API; otherwise delete it.* The port and the anti-corruption layer (above)
cover the shape of the foreign node, but not its will: their contract changes
without us, our quota is shared with them, and access can be shut.

- **their version is pinned, their changes are tracked:** deprecation notices
  are read by the keeper ("documentation"), not "we'll find out when it
  falls over";
- **the contract is checked at the source, not at the stub:** the same port
  contract suite ("tests") gets a third run, after the stub and our adapter —
  against their sandbox, on a schedule rather than on every merge; without a
  sandbox, against the live API, but only the operations that leave nothing
  irreversible behind — a charge or a sent message cannot be cleaned up — and
  the report names the rest as unverified; otherwise the drift is found by
  users, while our green tests confirm our own fiction about their behaviour;
- **their limits become ours:** rate limits are derived from their quota
  ("users"), otherwise the quota runs out for everyone at once; their "too
  often" error is an ordinary use case with a wait, not an outage;
- **the price of leaving is named before entering:** what we do if the
  service, tariff or account disappears, and how we take our data out. The
  port makes replacement possible, not free; the estimate goes in an ADR.

**A port per capability, not per component · ISP.** `[inherited]`
The sign of a violation: an implementation writes a stub for a method nobody
will call on it. A "read-only" port is a meaningful thing.

**Safe behaviour is the default, not a manual assembly.** `[inherited]` If a
protection can be left unwired, one day it will be. The Composition Root — the
one place where the object graph is assembled — exposes operations, not use
cases: in this rule an operation is a use case already wrapped in its
protections, and the bare one is not reachable from outside. The unsafe path is
inexpressible. **Checked by** (`[taken on faith]`): a test calls every exposed
operation with valid input as an actor without rights, and each answers with the
refusal of access — a validation error does not count — except those granted to
`anonymous` by name. *Reread at every new USE CASE, not at every new
implementation of a mechanism* (appendix, item 1).

**The second of a kind is a test of the frame, not a feature.** `[inherited]` A
generalisation from one example is not a generalisation. If adding the second
implementation or the second module required editing the core, the
generalisation failed, and that is a **result**, not a failure: the core is
reworked now, while there are two, and the decision goes in an ADR.

---

## 2. One capability, one place · SRP at the system level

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

**Heavy work goes to a background job, reaction to a fact goes through an event;
the rules for both are in `docs/events.md`.** The consumer's response does not
wait for mail or for an external API whose result it does not need; "before" and
"during" live in one seam of the use case, not in per-method hooks. The names,
so it is visible what exists:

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

---

## 3. Model and data at the boundary · DDD, DTO, validation

**An invalid state must be inexpressible.** `[inherited]`
Replace the check with a type: a Value Object validates in its constructor,
different entities are different types, not "an identifier string". A type
catches what otherwise only a review would point at — and not always
(appendix, item 2).

- **limit** (`[taken on faith]`): a type is introduced when the value has a
  rule (format, range, invariant) or when it can be confused with another
  value of the same primitive — two identifiers, two currencies. Where there
  is neither, the primitive is more honest: a wrapper without an invariant is
  ceremony instead of protection;
- **checked by** (`[taken on faith]`): a linter forbids primitives in public
  `Domain/` signatures, with a pointwise exception for a value inside the limit
  above; a shared contract suite for values ("tests") — the constructor rejects
  the invalid, equality by content, immutability. A type that validates almost
  always is worse than none: people rely on it.

**An entity and a value are equal in different ways, and the mix-up is not
visible at once.** `[taken on faith]` An entity is equal by identifier and lives
in time: an order stays itself when every field changes. A value is equal by
content and immutable: two `Money(100, EUR)` have neither history nor any sense
in being told apart. Hence the lifecycle: an entity has an identifier, a value
has only a constructor. A repository belongs to an *aggregate*: an entity
together with everything that is changed only through it. It breaks silently: an
entity compared by fields gets doubled in a set after a field edit; a value
compared by reference is not found where it was put. **Checked by:** the
contract suite ("tests") — entity equality by identifier, value equality by
content, hash by whatever equality is by.

**A shared value lives under a name in one place, not as a literal across the
code.** `[taken on faith]` The status `"active"` typed in five places is
five copies of one decision: an edit finds four, and the typo in the fifth is
silent until production — the same grep that finds half the cases
("language"), the same duplicated decision ("one capability"). Where it goes
depends on the nature of the value:

- **a closed set of variants** (statuses, rights, event kinds; roles are data,
  "users") — an enum or a sum type; exhaustiveness of a `switch` over it is
  checked by the compiler or a linter ("OOP");
- **contract literals** (machine error codes, event and queue names, keys,
  headers) — named constants in one place; from then on an error code is as
  stable as a contract ("external contract");
- **what changes during operation** (limits, tariffs, schedules) — not a
  constant but an application setting in the database ("configuration"): a
  value frozen in code is bought back with a deploy;
- **interface strings** — language files ("language").

A value lives next to its owning type (order status in the orders module), and
other modules take it through a declared export, not by importing from someone's
internals ("one capability"); only what no module owns lives in `Shared/`.

- **limit:** a name is needed for the shared and the contractual; a local
  literal with obvious meaning and expected values in tests are not improved
  by a name — the constant `ZERO` is worse than zero;
- **checked by:** a linter on magic literals outside declarations
  (`docs/stacks.md`), exceptions are pointwise and with a reason; `switch`
  exhaustiveness over an enum — by the build ("OOP").

**A singular baked into the schema is bought back by a rewrite.**
`[taken on faith]` "Just one for now" is about today's count; the schema is
about what is allowed: payment provider, currency, data source, warehouse,
account — everything that can become plural is modelled as plural from day
one: a table with rows instead of a singleton, a foreign key instead of "one
per system", an identifier in the contract instead of an implied "that one";
a "one per system" setting for a plural entity is the same baked-in
singularity, it is keyed by owner ("configuration"). The prices are
asymmetric: a plural schema with one row costs a foreign key; a singular one
at the second row costs rewriting queries and mechanisms, the same trouble as
single-user mode ("users").

- **the plurality question is in the brief, per entity** ("workflow");
  unknown counts as "may become several", by the asymmetry above;
- **plural is the schema, not the mechanisms:** the logic works with one
  while there is no second; the second gets registered, not branched ("one
  capability"), and the frame is tested precisely by it ("architecture").
  Multiplying interfaces and orchestration before the second is YAGNI;
- **checked by:** an entity declared plural carries a test with two
  instances — the second row does not break reads and is not confused with
  the first; hidden `LIMIT 1` and "unique because there is one" are caught
  exactly by it.

**A pass: one entry check instead of copies per use case.** `[inherited]`
`AccessGuard` (hereafter the **pass**) collects access right, ownership, role
("users") and fitness — the resource is in a state that allows the action — into
**one type**, and the resource descriptor, the object a use case needs in order
to touch the resource, is obtained ONLY through it. The pass answers in two
stages: access — right, ownership, role — then fitness, and only a fresh run
that has passed both gets the descriptor; a repeat of a completed run is shown
its earlier result after the first (`docs/events.md`, `[taken on faith]`). Not
"the rule moved to a function", but a rule that **cannot be skipped anywhere**.
The most expensive inherited lesson: checks copied into three use cases mean
that "fix it" is fixing one copy of three (appendix, item 3). A job, a scheduled
run or a subscriber has no logged-in user: it presents the rights of the user it
acts for, whose identifier travels in the payload, or of a named system actor
with its own narrow role. A caller who has not logged in — login, registration,
a public read — is the actor `anonymous`, with the rights given to it by name,
none by default. There is no call without an actor. *As a noun for access, "the
pass" means only this; a "deletion pass" or a "revision pass" is an ordinary
pass over the text.*

**What is shared must be the list of mandatory checks, not just the types.**
`[inherited]` A new module that inherited the types but not the list of checks
will repeat all the mistakes of the first — one per layer. The list is the
pass's contract suite ("tests"), one per system: access right, ownership, role,
fitness, and "not yours" answered like "no such thing" ("security"); and, on one
command that cannot be done twice, such as a payment: a repeat of the completed
run (the earlier result), a new attempt (refused by fitness), a repeat after the
right was revoked (refused by access). **Checked by** (`[taken on faith]`): the
suite runs over every resource type registered with the pass, so a new one is
tested without anyone remembering to add it.

**Data crosses a boundary as a DTO, not as an array.** `[taken on faith]`
An array, "raw" JSON or an anonymous structure wandering between layers is a
deferred error: a typo in a key lives until the production launch, and only
the author knows the set of fields. Every boundary has its own type:

- input (`CreateOrderRequest`), output (`OrderView`, "output"), exchange
  between modules ("one capability") — **separate DTOs**, and none of them is
  a domain entity: a DTO changes with the contract ("external contract"), an
  entity with the rules;
- **a DTO is immutable and valid from birth:** constructed means checked, and
  nobody re-checks downstream. A half-valid object that "will be checked
  later" will not be;
- fields are of concrete types (`Money`, `Email`, `UserId`), not `string`
  everywhere: values travel from there on, and most checks disappear together
  with the possibility of a mistake;
- **DTO ↔ entity mapping is in one place** ("one capability"): a mapper
  next to the DTO it builds — input in `Application/`, output in
  `Presentation/` — not in a controller and not in a template.

**Validation is one library and one layer, not checks across the code.**
`[taken on faith]` Take a ready, good-quality package
(`docs/stacks.md`), not hand-written `if`s in every handler:

- rules are declared **declaratively next to the DTO**, so the set of fields
  and the constraints are read in one place — and land in the specification
  ("documentation");
- the check happens **at the boundary, once** ("security"): from there on
  there is no untrusted data in the system;
- a validation failure is a **machine-readable list** "field → error code",
  not a string for a human: the presenter assembles the string from the code
  ("output") and localises it ("language");
- **business rules are not format validation.** "Date not in the past" is
  validation, and a job that runs later asks it again as a condition of its own;
  "this slot is already taken" is a domain decision, and its place is in the
  domain, not in an annotation.

**Two names for one thing become two things in the code · Ubiquitous
Language.** `[inherited]` A term in code, in a
document and in conversation is one. Diverging names are the first sign the
model is wrong.

---

## 4. Transactions · Unit of Work

**A change consists of all its parts or of none.** `[inherited]` One consumer
operation, one transaction, shared by every module it touches; commit at the end
of the use case and nowhere else (one exception, `[taken on faith]`: the start
of an operation that cannot be undone is committed before its call,
`docs/events.md`). The Unit of Work is our own port, not a library type: a rule
that can be bypassed will be bypassed.

**An external system without rollback is a separate conversation.**
`[inherited]` When a shared commit is physically impossible (an external
API, the file system) and the response needs the call's result — a call the
response can do without goes to a job after commit (`docs/events.md`):

1. the order is **external first, then the database transaction**: the call is
   made **before it is opened**, not inside — otherwise "no network calls inside
   a transaction" ("database") is violated and someone else's timeout holds our
   locks. A cut leaves an external record without a row, and that is cured by
   reconciliation — and the reconciliation appears together with the first such
   use case, as code with a test for a cut between steps, not as an intention;
   the reverse order leaves a mismatch nothing can detect. Once the call has
   succeeded, the transaction is retried without it, and if it still fails, that
   is a cut (item 3 below). **This order is for effects that can be undone**
   (`[taken on faith]`): a charge or a shipment goes through a job, "the
   external step" in `docs/events.md`;
2. **write the new first, then remove the old**: a cut leaves duplicates —
   they are visible and get fixed; emptiness is not visible;
3. **a multi-step use case reports which step it was cut at.** An ordinary
   failure ("the state did not change") and a cut ("the new is written, the old
   is still there") are **two different response codes**, otherwise people will
   be sent to fix the untouched (appendix, item 4).

**A part of the change handed to the caller on their word of honour is the
same violation.** `[inherited]` "Now you must save X" gets committed by
half on the day one of the sides goes down.

**A retry must not double · idempotency.** `[taken on faith]` Everything that
can arrive twice — a client retry, a queue delivery, a job restart — carries an
idempotency key; the retry returns the previous result instead of doing it a
second time. The key belongs to one caller and one command; the same key with a
different input is refused. It is looked up before any external call
(`docs/events.md`) and stored with the result, under a unique constraint, in the
use case's own transaction. It is kept longer than the longest automatic retry,
and for as long as a job that carries it is still in the queue or the
dead-letter; a reissue by hand after that is checked by a person first. *A
related but different trouble — concurrent calls by one owner — was paid for
live and is closed by the per-user queue ("users"). Idempotency does not replace
it: a race and a retry are different troubles, and protection from one reads as
protection from both exactly until the first failure.*

---

## 5. Database · Repository, ORM, migrations

The rules are in `docs/database.md`. Here are the names, so it is visible
what exists:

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

---

## 6. Observability · logging, notifications, health

The rules are in `docs/observability.md`. Here are the names, so it is
visible what exists:

- Cross-cutting facilities are laid down on day one
- Logging goes through the standard interface
- One log channel; behaviour by decorators · OCP
- Important milestones are logged without exception
- Notifications have one entry point, from day one
- Technical alerting hangs off the log, not written separately
- User notifications never go through the log
- The log has a growth limit and a retention period
- Metrics have a mandatory minimum and a limit on distinctions
- The chain does not break at a process boundary
- The observability store is a replaceable adapter and does not share the
  fate of what it observes
- Spend is a metric with a ceiling, not a bill at month end
- Health is a route, not a guess

---

## 7. Output to the user · Presenter, channel adapters

The rules are in `docs/presentation.md`. Here are the names, so it is
visible what exists:

- Nothing prints on its own
- The channel is an adapter; the form is its concern
- The format is chosen for the device, not for the code's author
- An error is rendered as carefully as a success
- Checked by tests, not by eye

---

## 8. OOP · encapsulation, composition, polymorphism

`[taken on faith]` — the whole section: classics, not bought with a mistake
of ours.

**An object is responsible for its own state.** Outward goes behaviour, not
fields. A public setter is an invitation to restore the invariant somewhere
else, and one day it will be restored wrongly.

**Tell, Don't Ask.** `order.confirm()`, not a status check and an assignment
on the caller's side: "asked and decided outside" is a rule that has left the
type it belongs to.

**Do not reach through objects · Law of Demeter.** `a.b().c().d()` ties the
caller to someone else's structure.

**An anaemic model is not a model.** A type made of fields plus a service made
of procedures is a struct and functions with ceremony. Data and rules live
together ("model and data").

**Composition over inheritance.** Inheritance is for substitution (LSP,
"tests"), not for reuse; decorators stack, a hierarchy does not.

**Polymorphism over branching on type.** A `switch` on the kind of entity in
three places is a missed port. The exception is a closed set of variants (a
sum type) whose exhaustiveness is checked by the compiler or a linter: there a
`switch` is more honest than a hierarchy.

**Immutability by default.** Mutable shared state is the source of races and
of the question "who changed this".

**Checked by:** a linter, tools by stack in `docs/stacks.md`: final and
read-only by default, a cap on inheritance depth (the number is set once in
the linter's configuration: the lowest the framework's own base classes
allow), exhaustive branching over
a closed set. In a language without classes (Go, Rust) the inheritance rules
do not apply; the rest do. Public setters in `Domain/` and call chains
through foreign objects have no stock rule in any stack — a custom linter
rule, or review until one is written. "Tell, Don't Ask" and the anaemic
model have no mechanical check: they are a review question, and that is
their limit.

---

## 9. DRY, YAGNI and ready-made solutions

The rules are in `docs/ready-made.md`. Here are the names, so it is visible
what exists:

- Look for a ready-made solution first, and only then write your own
- A dependency ages even when nobody touches it
- A rule lives in one place · DRY
- Do not write ahead · YAGNI

---

## 10. Tests · TDD, choice of kind by risk, mutation testing

The rules are in `docs/tests.md`. Here are the names, so it is visible what
exists:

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

---

## 11. Configuration and secrets · 12-factor, fail fast

The rules are in `docs/configuration.md`. Here are the names, so it is
visible what exists:

- There are two kinds of settings, and they must not be confused
- Secrets come only from the environment or a secret store
- Application state is in the database, not on disk
- Configuration is validated at startup
- The default is safe
- A capability is born with a switch, otherwise turning it off costs a deploy
- Rebuilding ships untested bytes · one build, many environments
- Infrastructure is brought up by code, not by hand in a console
- The target machine is declared in numbers, and the check runs on it

---

## 12. Security · least privilege, secure by default

The rules are in `docs/security.md`. Here are the names, so it is visible
what exists:

- Least privilege
- An error is part of the contract
- Everything that comes from outside is untrusted
- Before sending anything out, a check that nothing forbidden leaves
- Sensitive data does not leave for the cloud through any door
- A check that fires on false positives is switched off on day one
- Output is escaped by context, not from memory
- A browser session is a cookie with flags, rotation and expiry
- A mutating request is protected from forgery
- A database leak is not a password leak
- Login cannot be brute-forced
- Security headers and CORS on every response, by test
- A user's file is its content, not its name
- An outgoing request to a user-supplied address does not reach the internal
  network
- A security event is a milestone before the investigation, not after

---

## 13. Users, sessions, channels · identity, RBAC

The rules are in `docs/users.md`. Here are the names, so it is visible what
exists:

- One identity, many channels
- There are many users from day one, and a user has a role
- Multi-tenancy is in the schema, not added later
- Authorisation on every access, not at session login
- A dialogue session is state in the database
- Concurrent calls by one user double the state · the per-user queue
- Flood is suppressed at the entrance, before the queue
- Support is a role in the system, not access to the database

---

## 14. External contract · API, versioning

The rules are in `docs/api-contract.md`. Here are the names, so it is
visible what exists:

- Compatibility is broken explicitly and in advance
- A failure is part of the contract
- Compatibility is checked by a test
- Limits are declared
- Load numbers are named before, not after, the first failure

---

## 15. Workflow · brief, plan, git, review, CI

The rules are in `docs/workflow.md`. Here are the names, so it is visible
what exists:

- Code does not start until the brief is done
- The design is drawn before the plan if the capability spans more than one
  module or adds a load-bearing node
- The plan is written before the code and reviewed from three angles, not
  three times
- A branch lives briefly; a commit does one thing
- One wrong step costs the whole day's work when there is nothing to return to
  · a commit at every green step
- A rewritten history takes away the way back
- Two executors in one directory overwrite each other's work
- The next session starts from guesses when the state of the work lives in a
  conversation · the progress log
- A commit is not done until it is pushed
- Green CI is the condition for merging
- Nobody can say what is running or what has changed since · the project's
  version
- An unreviewed change carries its author's blind spot into the main branch
- The check is proportionate to the edit's weight
- A review with no findings is either honest or blind — a fake tells which
- The report names what was checked, not what was inferred
- Fix the class, not the case
- A review applies to a version of the code, not to the code
- Every fix has a test that failed

---

## 16. Documentation

**A contract does not count as changed until the document is changed.**
`[taken on faith]` A route, a field, a response code, a limit are not done until
the specification describes them exactly. Held by a check: a test compares
routes, fields with their types and requiredness, response codes and limits with
the specification **in both directions**, a difference fails the build, and the
check itself is checked by a fake. A document a day behind lies for a whole day
— long enough for someone to write a client against it.

**Every document has one job, visible from its name.** `[inherited]` — the
principle; `[taken on faith]` — the contents of the table. The rules ship
the files whose question is a section of the rules, plus the cold-review
set, the practices, the stacks and the debt register; the others are the
project's own and appear when their "grows with" event first happens.

| file | question | grows with |
|---|---|---|
| the root rules file (this one) | how we work here | every new mistake |
| `docs/structure.md` | where things are ("one capability") | a new kind of file |
| `docs/capabilities.md` | where this is done ("one capability") | a new capability |
| `docs/architecture.md` | how it is built, what exists | a change of composition |
| `docs/adr/NNNN-*.md` | why we decided so | every decision |
| `docs/prior-art.md` | what already exists in the open; what we looked at and why we did not take it | before a new capability |
| API specification | the external contract ("external contract") | a contract change |
| `CHANGELOG.md` | what changed for the user, by version ("workflow") | every change a user will notice |
| `docs/findings.md` | what happened **in this project**, by date: keeper and calendar, incidents, deletions, revisions, experiments | every such event |
| `docs/brief-*.md` | what exactly we are building and what we do not know yet ("workflow") | when "workflow" asks for one |
| `docs/plan-*.md` | in what order we build, when a part is closed and where the work stands now ("workflow") | when "workflow" asks for one |
| `docs/cold-review.md` | how to run a cold review ("documentation") | a procedure edit |
| `docs/cold-review-handoff.md` | the text handed to the cold reader | a procedure edit |
| `docs/cold-review-log.md` | what the cold reviews found ("documentation") | every review |
| `docs/database.md` | the rules of the "database" section | a rule edit |
| `docs/observability.md` | the rules of the "observability" section | a rule edit |
| `docs/presentation.md` | the rules of the "output" section | a rule edit |
| `docs/configuration.md` | the rules of the "configuration" section | a rule edit |
| `docs/security.md` | the rules of the "security" section | a rule edit |
| `docs/users.md` | the rules of the "users" section | a rule edit |
| `docs/api-contract.md` | the rules of the "external contract" section | a rule edit |
| `docs/workflow.md` | the rules of the "workflow" section | a rule edit |
| `docs/tests.md` | the rules of the "tests" section | a rule edit |
| `docs/ready-made.md` | the rules of the "DRY, YAGNI and ready-made solutions" section | a rule edit |
| `docs/stacks.md` | which tool performs each named check, per stack | a new stack or tool |
| `docs/events.md` | events and jobs ("one capability"): dispatcher, queue, port contract | a rule edit |
| `docs/events-catalog.md` | which facts exist and who depends on them; generated by `events:list`, checked in CI | every event |
| `docs/practices.md` | the executor's working practices: probes, tools, reports | every paid-for lesson |
| `docs/verification-without-ritual.md` | a one-page digest of the verification rules ("tests", "workflow", `docs/practices.md`), to hand out on its own | an edit of those rules |
| `docs/debt.md` | what was deferred deliberately: price and trigger condition ("debt") | every deferred decision |
| `docs/runbook.md` | what to do when it breaks | the first deploy, then every outage |
| `docs/measurements.md` | how to run an experiment on the environment's behaviour ("measurements") | a new kind of experiment |

**Clarity is checked by a reader without history, not by rereading.**
`[taken on faith]` The author cannot read this file for the first time: they fill in
the gaps silently, so their rereading confirms what they understood, and what
breaks is what they did not. A cold review runs on a version considered ready,
on request or on the keeper's calendar, instead of rereading; the input is
artifacts only; the procedure and the kinds of findings are in
`docs/cold-review.md`. The reviewer has nothing to judge the rules' correctness
with — they report what cannot be acted on from the text alone. **The result is
a number:** how many times they would have had to ask the author; it grows from
review to review — the document is drifting into "clear to those who were
there". One reader is cold once — spend them on a version you consider ready.
**Checked by:** an entry in `docs/cold-review-log.md`; an edit from a finding
links to it.

**Decisions go in ADRs.** `[taken on faith]` Context, options, choice,
consequences. What is refuted is marked, not deleted — together with a note
on what was wrong with the experiment.

**A new checkout cannot be started or tested · the README.** `[taken on faith]`
It answers three questions: how to bring it up, how to run the tests, where to
look next. **Checked by:** CI runs its first two answers ("one capability").

**The document has a calendar revision, and it has a name on it.**
`[taken on faith]` Every other mechanism here fires on an event — an outage,
an argument, a weight threshold. While there are no events, nobody rereads
the document, and "the table has not changed for months" has nobody to
notice it: observation without an observer is not observation. So the
revision happens **at least once a quarter** — a deploy is a good moment for
it, not a condition — and it has **one keeper, named by name** — not "the team": a
document everyone maintains is maintained by no one. The keeper does not
decide alone; they are obliged to run the pass and bring out the findings.

The keeper also runs **the project's whole calendar** — otherwise the
periodic obligations scattered across the rules are done by no one: the
restore-from-backup check ("database"), the contract run against the
third-party API ("architecture"), dependency updates ("DRY, YAGNI and
ready-made solutions"), the cold review ("documentation") and the revision
itself. Until the project names its own intervals: the restore check and
the revision quarterly, the contract run weekly, minor dependency updates
monthly, a cold review on every version considered ready and at least twice
a year. The list is at the top of `docs/findings.md`, under the keeper's
name; a missed date is a finding, not forgetfulness.

The pass goes by a list, not by "rereading":

1. **tags:** what became `[verified]` since last time; what has stayed
   `[taken on faith]` for the third revision in a row (each entry names the
   rules it examined here; the count is read from the entries) — give it a
   check, or delete it if nobody can name the damage any more; one that has both
   stays, on faith;
2. **the non-compliance table and `docs/debt.md`:** have the conditions
   fired; are there known violations not recorded there — direct pushes
   that carried product code among them ("workflow"); rows without a price
   or a condition, and exceptions of the dependency scan past their date,
   are removed;
3. **uncheckable rules against today's tools:** the stack is chosen, the
   linters exist — which rule can now be assigned a check;
4. **dead rules:** whose damage is no longer possible (header) — delete, not
   move;
5. **weight and drift:** the size of the root against the threshold, the
   number of questions in the last cold review.

- **limit:** the revision is not a review of the whole file; a pass over the
  five items, an hour, the result is edits and an entry in
  `docs/findings.md` with the date and the outcome per item. A review with
  no findings three times in a row — a fake gets planted ("workflow");
- **checked by:** a revision entry with a date; its absence for a period is
  in itself a finding of the next revision.

**The road runs both ways:** an explanation longer than the rule goes to
`docs/`; a conclusion from `docs/findings.md` that cost time rises into the
rules as a line — otherwise it will be discovered again in a year. The tag
becomes `[verified]` only if the entry is an incident (header).

---

## 17. Debt

**Debt has a trigger condition**, `[inherited]` otherwise it lives forever
and becomes an ornament of the register (`docs/debt.md`): "we fix it at the
third user of the file", "at the first failure on the live system".

**The price of debt is checked, not inherited.** `[inherited]` Debt with an
inflated price is indistinguishable from real debt — both look like "bearable
for now": before citing the price, recompute it (appendix, item 11); and
debt whose price cannot be named today is not debt but a habit of writing
things down.

---

## 18. Experiments and measurements

The rules are in `docs/measurements.md`. Here are the names, so it is
visible what exists:

- A number without its measurement conditions is not a number
- A measurement contradicting a green test is suspected first
- A simulation of the system is not evidence about the system
- Narrowing down without a rebuild from scratch is not narrowing down
- Measure the identity you are checking
- A negative result is recorded on a par with a positive one

---

## Checklists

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
- [ ] clone + one command = working environment ("one capability")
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

**Before the first deploy** — without this nothing can be shown outside:

- [ ] staging on the same migration chain, version check; a snapshot of the production schema once production exists ("database")
- [ ] dialogue state in the database, if there is a conversational channel; idempotency key on incoming messages ("users", "transactions")
- [ ] if there is background work — queue and events: the full port contract
      suite, the event catalogue in CI ("one capability")
- [ ] API specification and its check by a test ("documentation")
- [ ] the project's version: a tag set by CI, an entry in `CHANGELOG.md`, the number in the log and on the "ready" route ("workflow")
- [ ] backup + verified restore ("database")
- [ ] deploy rollback verified, from the second deploy on: the previous version reads and writes on the current schema ("database")

---

## Appendix. Where the rules came from

Incidents from previous projects: items 1–13 — a local gateway to macOS
system services; items 14–18 — a web project run with a model executor (full
write-ups in `docs/practices.md`). Here they are unverifiable — treat them as
**testimony, not proof**: that is exactly why such rules are tagged
`[inherited]` and not `[verified]`. When something similar happens here, the
entry moves to `docs/findings.md` and the rule's tag changes.

1. **The mechanism was written, but the use case walked past it.** The
   protection against concurrent changes was written, tested and wired — and
   the second use case did not use it and repeated the state corruption one
   to one. The rule: safe behaviour is the default ("architecture").
2. **A type caught what only review had pointed at.** After splitting the
   identifiers into different types, the code that fabricated a fake
   descriptor with an empty identifier stopped compiling ("model and data").
3. **Checks copied into three use cases.** A leak of other people's names was
   closed twice and twice remained: "fix it" meant fixing one copy of three.
   Hence the pass as the only way to a resource ("model and data").
4. **Failure in the middle of a two-step write.** "Delete yours, insert the
   received" was committed as two transactions; a failure between the steps
   left the consumer without data, and the error message said nothing about
   it ("transactions").
5. **The health check requested access and hung for ten seconds.** The
   "alive" route must be cheaper than what it checks ("observability").
6. **749 lines written ahead were deleted** — not because they were bad, but
   because the task belonged to the consumer, not the service ("DRY, YAGNI
   and ready-made solutions").
7. **An edit of the mutation list cut 31 of 89; the report said "killed 53
   of 53".** A vanished mutant is more dangerous than a survivor ("tests").
8. **Both leaks lived in errors**, and one was designed as help for a human:
   the message "here is what actually exists" revealed other people's names
   ("security").
9. **Sixteen concurrent operations by one owner produced thirty records
   instead of two.** It was closed by a per-owner queue, not by repeated
   checks ("users").
10. **Twice in a row the found instance was closed while the neighbouring one
    was left** — an existence oracle and a name leak ("workflow").
11. **The price of debt was copied from someone else's half.** "We'd have to
    set up a second store" justified an unsplit type for years; on checking,
    it was twenty minutes of work ("debt").
12. **"Memory corruption in the compiler" that never was:** the cause was
    stale incremental build state; the workaround lived in the code for half
    a day ("measurements").
13. **A review of other people's projects cancelled our own expensive plan.**
    Before writing our own, seven open analogues were studied: one had a way
    to solve the access task through its own bundle identifier — cheaper and
    more reliable than the planned self-signed certificate. The same review
    showed what nobody had — that became the positioning ("DRY, YAGNI and
    ready-made solutions").
14. **The probe read a superglobal not populated in that context** — the fix
    was considered broken for hours; the control cost one command, and the
    conclusion was voiced before the control ("measurements", "workflow").
15. **A hand-written copy of the state machine gave a confidently wrong
    answer twice in an hour** — the raw rows refuted both ("measurements").
16. **About twenty mutation runs in one ticket,** where three would have
    sufficed for the same verdict ("tests", "workflow").
17. **All the production defects of a two-day ticket were found by a live
    run** — after five rounds of review and one hundred percent mutation;
    per-function tests were silent about a missed condition between surfaces
    ("tests").
18. **The probe "passed" because its filter matched nothing due to escaped
    quotes;** a config tied to line numbers silently shifted on an insert
    above — the tool traps are collected in `docs/practices.md`.

---

## Where we are not compliant right now

| rule | state | price | trigger condition |
|---|---|---|---|
| "origin tags" | the appendix is "the source of every `[inherited]`", but only 16 of the 54 rule paragraphs with that tag carry a link to their item (`scripts/lint-rules.py --stats`) | in an argument about the others there is nothing to reread but memory | first argument about a rule without a link → a link to an appendix item or a downgrade to `[taken on faith]` |
| requirement 1 (header) | at least 10 rule names state a principle or a label, not damage: "Tell, Don't Ask", "Composition over inheritance", "Polymorphism over branching on type", "Immutability by default", "Decisions go in ADRs", "Least privilege", "Parameterised queries only", "Limits are declared", "The default is safe", "One identity, many channels" | the name does not say what breaks; the reader has to open the rule to learn why it exists | the next edit of such a rule for any reason → it is renamed by its damage, the pointer name with it |
| requirement 2 (header) | 166 tagged rule paragraphs, 66 explicit "checked by" markers (`scripts/lint-rules.py --stats`, 2026-12-29); part of the rest name a check inside the text (CI, linters, tests), the others rest on review and memory — while "a rule that rests on memory does not hold". The checks named are obligations on a project's code: the starter ships only the document linter | review catches it while the team is small and remembers; as the file grows it catches less and less | first violation of a rule without a check that reaches production → the rule gets a check or leaves the root. **Before every rule addition — the question: what do we delete in exchange** |
| gates against shipping | the process optimises for correctness while a project dies of not shipping | zero today: there have been no releases yet | **six weeks without an external release** — a change that someone outside the team can use, an invited pilot included; not staging, not a feature switched off, not documents — counted from the last one or, while there has been none, from the first commit of code → the process is cut, not the product: the keeper proposes, the owner of the product decides; what is cut is the process around the code — the rounds of the brief, the three angles of the plan review, mutation at the closing of a part — down to what CI enforces by itself; a gate leaves CI by an edit that takes a branch and a review ("workflow"), never by a bypass; the rules about the product (security, data, transactions) are not touched; a record of the cut goes here too |

A rule moves here when it is **knowingly** not met and that is accepted for
now — not when someone intends to fix it. A row without a price and a trigger
condition is invalid. The rows above describe the rules as shipped; a
project that adopts them keeps the rows and adds its own.
A table that does not change for months on a live project is a sign the
document is not being read.
