# 5. Database · Repository, ORM, migrations

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

Moved out of the root rules file: the root keeps the rule names and a link
here. Checks, limits and tags are here; **what `[verified]`, `[inherited]`,
`[taken on faith]` mean and how they are promoted is in the root file's
header**. References like "section" and "appendix, item N" point there too,
as do the checklists and the non-compliance table.


**The database is an infrastructure detail, not the centre of the system.**
`[taken on faith]` The domain knows the `Repository` port — the interface lives
in `Domain/`, its implementation in `Infrastructure/` — not the ORM, the
connection or SQL. Driver types leaking into a use case mean the use case cannot
be tested without a database.

**An ORM is adopted but not allowed past infrastructure.** `[taken on faith]`
A ready-made ORM (`docs/stacks.md`) gives a standard way to describe the
schema, generate migrations and avoid writing boilerplate SQL by hand — that is
enough to take it. Conditions:

- **ORM entities do not leave `Infrastructure/`** ("one capability"):
  outward go domain objects or DTOs ("model and data"). Otherwise lazy
  loading fires in a template, and the domain ends up tied to a library that
  "architecture" said to keep behind a port;
- **the repository stays a port:** the ORM is a detail of its implementation,
  not the interface the use case sees;
- **generated migrations are read before being applied:** the generator
  knows nothing about production volumes and locks and regularly proposes a
  dangerous step;
- **a complex query is written explicitly.** When the ORM's expressiveness
  runs out, honest SQL behind the repository beats a mile-long chain: what is
  forbidden is concatenation, not SQL;
- **the number of queries is checked by a test** (N+1 below): the more
  convenient an ORM is elsewhere, the better it hides database round trips.

**A transaction is the boundary of a use case, not of a query.**
`[taken on faith]` The scope is set by the application layer through the
Unit of Work ("transactions"); a repository does not open transactions. The
isolation level is explicit where the logic relies on it. **No network calls
inside a transaction.**

**A connection comes from the pool and is always returned.** `[taken on faith]`
The pool size is set explicitly; `connect`/`statement`/ `idle-in-transaction`
timeouts are set; release is in `finally` or through a block API. An unset
timeout equals infinity. **Checked by:** a test with a pool of one — the use
case throws, the next one still gets a connection.

**Database failure is an expected state.** `[taken on faith]` Retries only for
retryable errors (deadlock, serialization failure), with an attempt limit and
jitter, and only on top of idempotency ("transactions"). What is repeated is the
whole local transaction with the decisions made in it, and never the external
call made before it.

**Parameterised queries only.** `[taken on faith]`
SQL concatenation is forbidden without exceptions; dynamic identifiers go by
allow-list. The application role has no DDL ("security"); DDL belongs to a
separate migrations account the service does not have at runtime.

**The schema changes by migrations, forward and one at a time.**
`[taken on faith]` Editing an applied migration is forbidden — only a new one;
**checked by:** the migration tool compares checksums of the applied ones, and a
difference fails the deploy. Compatibility both ways: **expand → migrate →
contract**, otherwise rolling back the application version means losing data;
the contract step waits until no running version, and none we may still roll
back to, reads or writes the old field. Long operations do not block the deploy:
indexes concurrently, backfills in batches outside the migration.

**There are three database environments, each with its own name.**
`[taken on faith]` **Production**; **staging** — permanent, with a snapshot
of the production schema, the deploy gate; **the CI database** — an
ephemeral container per run, from scratch. All three live on **one migration
chain** — only the connection string differs. A developer's local database
is not a fourth environment: it is the CI database run by hand, built from
scratch by the same chain, and nothing is true only there:

- CI runs the migrations from scratch (catches a broken chain) and on a
  snapshot of the production schema filled to production-like volumes with
  synthetic or anonymised data ("security") — it catches a step that is
  instant on an empty table and holds a lock on a full one. The second run
  switches on together with the appearance of a production environment —
  before it, CI runs "from scratch" only;
- a production deploy does not start until the migration has passed
  staging;
- schema version comparison is automatic: each environment is compared with the
  version expected at that step of the rollout, and a mismatch stops the deploy;
- **production credentials are unreachable from non-production
  configurations**: different accounts and secrets, otherwise one day a
  `TRUNCATE` goes to the wrong place;
- how exactly the environments are provisioned is the provider's question
  (branching, an instance, a container), decided in an ADR; the lower bound
  is that non-production data is not in the same namespace as production.

**A backup never restored from is not a backup.** `[taken on faith]`
Backing up the production database and file storage is automatic; a restore
**is verified by restoring** on a schedule, not by an outage. For a system
whose whole state is in the database ("configuration"), losing the database
equals losing everything.

**Tests work with the real DBMS.** `[taken on faith]`
A repository stub tests the use case; the rules of the database itself —
uniqueness, cascades, isolation, time zones — only on the same DBMS of the
same version. An in-memory substitute of another DBMS tests the substitute.
The contract suite is shared ("tests").

**N+1 is caught by a test, not by eye.** `[taken on faith]` On a list
request — a check of the number of database round trips.

**A relation is held by an identifier, not by text that will one day be
rewritten.** `[taken on faith]` Every entity has its own immutable key, and
references between tables and databases go by it. A currency code, an SKU, a
login, a slug, a status name, a file name, an e-mail are **data**, not a key:
they get edited, renamed, reused after deletion, and sometimes they change
on the side of a foreign system ("architecture"). A key that has meaning is
one day changed by meaning — and the reference either breaks or silently
points elsewhere.

- **the human-readable label lives in a field** next to the key: uniqueness
  is put on it as a constraint, references are not; a rename becomes a
  one-row edit instead of a cascade;
- **a foreign identifier is text too:** another system's external key is
  stored in its own field next to our own key (`identities`, "users"); it
  does not replace ours and does not spread across tables;
- **between databases** the reference is the same immutable key, not a name:
  the other database has no way to tell that it renamed a row, and the
  desync is never detected at all;
- **a key is not reused** after deletion: a freed number attracts other
  people's old references. A deletion that references must survive is a
  flag, not a `DELETE`;
- **limit:** a reference list of immutable codes defined externally and
  living in code as an enumeration ("model and data") is a legitimate key; a
  mutable name never becomes one;
- **checked by:** foreign keys are declared in the schema (the database
  itself will not let you reference the non-existent); a rename test — the
  label changes, all relations stay intact.

**An externally visible identifier is not enumerable.** `[taken on faith]`
A sequential number in a link or an API response is a ready-made enumeration
("security") and a public counter of our volumes. Outside — an opaque
identifier; inside, the key may stay sequential; the format choice with its
price (UUIDv7 reveals creation time, random is more expensive in the index)
goes in an ADR **before the first migration**: a format cannot be retrofitted.

**Time and money are not `float` and not "server time".** `[taken on faith]`
Store in UTC; money as integers in minimal units or `decimal`.

**Time zone is a display property, but it must be known.** `[taken on faith]`
A point in time is stored in UTC with a zone (`timestamptz`), not as "naive"
time without one: a naive value is read as local by whoever read it, and
diverges silently. It is displayed in the zone of whoever is looking: the
user's zone is stored **as a zone name** (`Europe/London`), not an offset —
the offset changes twice a year, the name does not. The zone comes from the
profile, otherwise from the channel, and only then from the project default.

- **the operation's zone is saved if a decision is made by it:** "at 9 am
  local" is `Europe/London`, not `+01:00` frozen at write time;
- **a day, a month and "today" are local notions:** a daily report, a daily
  limit and a reminder are computed in the owner's zone, otherwise the day
  boundary drifts for half the users;
- **the daylight saving transition is not a rarity but a mandatory case:** the
  hour that never was and the hour that happened twice break schedules and
  repeats. The default is that of iCalendar (RFC 5545, section 3.3.5): a time
  inside the gap uses the offset before it (02:30 runs at 03:30), a repeated
  time runs once, at its first occurrence; a billing date or a deadline that
  needs another answer says so in the brief;
- **checked by:** tests on the transition hour in both directions and on a
  user whose zone differs from the server's; the clock goes through a port
  ("architecture"), pinned in tests ("tests"); a linter forbids naive time
  and "now" past the port.

---
