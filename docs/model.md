# 3. Model and data at the boundary · DDD, DTO, validation

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

The names of these rules are in `.claude/rules/model.md`: Claude Code loads
that list when it opens such code. What the tags `[verified]`, `[inherited]`
and `[taken on faith]` mean is in `docs/rules.md`. A section named in quotes
is found by the map in the root file; "appendix, item N" is in
`docs/origins.md`.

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
Language.** `[inherited]` A term in code, in a document and in conversation is
one. Diverging names are the first sign the model is wrong.
