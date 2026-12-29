# Events and jobs · dispatcher, subscriber, queue, outbox

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

Moved out of the "one capability" section of the root rules file: the root
keeps the rule names and a link here. Checks, limits and tags are here;
**what `[verified]`, `[inherited]`, `[taken on faith]` mean and how they are
promoted is in the root file's header**. References like "section" and
"appendix, item N" point there too, as do the checklists and the
non-compliance table.

Events and jobs share one file because they share one mechanics:
at-least-once delivery, an idempotent receiver, a payload version, leaving
after commit. The difference is in meaning: **an event is a fact with zero or
many subscribers; a job is a command with exactly one handler.** Neither is
written from scratch: the queue library is chosen for the stack ("DRY, YAGNI and
ready-made solutions"), and the rules below are what one **checks** in the
library taken, plus a thin adapter.


## Three mechanisms, not three kinds of event

"Before", "during" and "after" an operation are three different things, and
the main damage in this topic is mixing them up:

- **"before" is a check** (policy, middleware, guard): ordered, able to
  **forbid**;
- **"during" is a decorator** (logging, timing, transaction, retry): wraps
  the call, does not change the result;
- **"after" is an event:** an accomplished fact, cannot forbid, leaves after
  commit.

What frameworks call pre-events (`before_save`, `pre_persist`,
`kernel.request`) are checks and decorators; the rules below call them that.

**All three live in one seam, not in every method.** `[taken on faith]`
"Before" and "during" live at the use case boundary: a command pipeline with
one ordered list of middleware in bootstrap. The order, outermost first:
logging and timing, so that a refusal is recorded too; the per-user lock,
for a command run in the request ("users"); the pass and boundary validation
("model and data"), under the lock, so that they read the state the previous
call left; the transaction, which commits when the use case returns — that
is "commit at the end of the use case" ("transactions"). A use case that
calls an external system without rollback declares that call as a step of
its own, and the pipeline runs the step after the pass and before the
transaction ("transactions"). "After" is raised by the aggregate
(`record(OrderPlaced)`) and handed over by the `UnitOfWork`. Replacing the
execution is a port decorator ("OOP"), visible in the container assembly.
Hooks like
`Method::onBefore` / `onAfter` at "important places" in the code make a
method's behaviour a function of whoever is subscribed today, and the method's
name a contract that a rename breaks: the control flow stops being readable
from the code. **Checked by:** a linter — calling the dispatcher is allowed
only in the pipeline, in the aggregate's `record()` and in the `UnitOfWork`;
there is one middleware list in the system. **Limit:** a product extended by
third parties without access to the repository (a CMS, plugins) is a separate
capability with a hook registry, typed payloads and a version; **trigger
condition** — the first foreign extension. A method that needs its own
before/after is a use case or a port's concern.

**"Before" can forbid, "after" cannot.** `[taken on faith]`
A subscriber that throws an exception fails an operation that has already
happened — the order is paid, the email did not go out, and the customer sees
an error. A check hidden in a listener is bypassed by another listener or by
a change of registration order. Hence by types: a check returns a decision
(`Allowed | Denied`), a subscriber returns `void`; a subscriber's failure is
its own record and retry ("one subscriber's failure"), not the use case's
result. **Checked by:** a contract test — the subscriber throws, the use case
returns the same as without it. **Limit:** a synchronous step in the same
transaction (updating the read model of its own context) is not a subscriber
but a step of the use case, written in the use case where it is visible; no
subscription is created for it.

**An event is a fact, not a command; a job is a command, not an event.**
`[taken on faith]` `OrderPlaced` is an event: past tense, an immutable
payload of identifiers and facts, no entities and no waiting for a reply.
`SendReceipt` is a job: a verb, one handler, waits to be done. An event with
a single listener whose result the use case depends on is a hidden command:
someone will add a second listener, and order becomes behaviour.
**Checked by:** an event is a type from the registry implementing
`DomainEvent`; a job is from the registry, with exactly one handler; the
payload is serialisable (a round-trip test). Past tense in the name is for
review: a suffix linter catches `Placed` but not `Sent`, and it must not be
claimed as a check. Names are contract literals ("model and data"): a rename
is a migration, not an edit.

**An aggregate state transition is an event.** `[taken on faith]`
A fact happened, but a second module or a notification cannot learn of it
without reaching into the first — and the capability gets rewritten for the
sake of a subscriber. The opposite damage is an event for nobody: a
catalogue of noise. So the boundary is named: every transition of a closed
set of states ("model and data", enum) raises an event, and only that does.
**Checked by:** a test compares the set of the aggregate's transitions with
the set of its events — a transition without an event fails, an event without
a transition fails. **Limit:** a field change without a state change is not
an event until there is a subscriber; technical facts (a retry, a cache miss)
go to the log ("observability"), not to an event.

**Events and jobs leave after commit, by one path.** `[taken on faith]`
Recording an event or a job is part of the change that produced it: on
rollback they do not exist, on commit they run at least once. Recorded
separately, after commit, a crash in between silently loses the email;
delivered before commit, the subscriber gets uncommitted state and an email
about an order that does not exist. So the entity collects events, the
`UnitOfWork` writes them in the same transaction — to the queue table or the
outbox; a use case enqueues a job through the same `UnitOfWork`, never
through the queue client — and delivery to subscribers starts only after commit
("transactions"). **Checked by:** the `UnitOfWork` contract suite — rollback
→ zero deliveries, commit → at least one. How it is achieved is an adapter detail:

- a queue **in the same database**: enqueuing is an insert in the same
  transaction, no outbox needed;
- a queue **outside** (a broker, a separate store): an outbox table in the
  same transaction, a separate relay process publishes and marks; the network
  call stays outside the transaction ("database"), delivery is
  at-least-once.

**The trigger condition** for the outbox is the first queue outside the
database; before it, it is an extra process that also has to be monitored.
Outbox rows and idempotency keys have a horizon and deletion past it, like
the log ("observability"): a table that is only written to eats the disk.

**Who subscribes to what is visible in one command; the catalogue comes from
the registry.** `[taken on faith]` A subscription found only by reading all the
modules is hidden coupling: deleting an event is frightening because nobody
knows who depends on it. A hand-written event catalogue falls behind the
registry within two weeks, and a developer who trusts it subscribes to an event
that does not exist. So the registry is filled in bootstrap, a block per
module: events, subscribers and **what each subscriber publishes** (`emits:`);
after bootstrap the registry is frozen. The `events:list` command prints the
graph by module and writes `docs/events-catalog.md`: name, version, payload
fields, who publishes (module, use case), who subscribes, lane. **Checked by:**
a subscription after the freeze fails; a subscriber publishing an undeclared
event fails in a test; CI compares the generated catalogue with the committed
one — a mismatch is red. **Limit:** the catalogue is the contract, not the
meaning; "why this event" lives in an ADR or a brief. The brief's questions do
not grow: "which facts the capability produces" is a plan line and a sign of
"part closed" ("workflow").

**Subscribers depend neither on order nor on each other.** `[taken on faith]`
Behaviour that depends on registration order changes when lines in bootstrap
are reordered — and a test will not see it while the order matches.
**Checked by:** the suite runs with the subscriber order shuffled. **Limit:**
if order is needed, that is one subscriber or a process (saga) with its own
state, not two subscribers with an agreement.

**An event chain is finite.** `[taken on faith]`
Subscriber A publishes an event B subscribes to, and B publishes one A
subscribes to: a storm without a single exception. **Checked by:** the graph
of declared `emits:` (above) is checked for cycles in CI; in the dispatcher,
a causation depth with a hard limit; an event carries `correlation_id` and
`causation_id` ("observability"); exceeding the limit is a milestone and a
dead-letter with the reason "depth". **Trigger condition:** from the second
module that publishes events; in one module a cycle is visible by eye.

**One subscriber's failure is not the others' failure.** `[taken on faith]`
Shared delivery to all subscribers means a broken statistics listener blocks
the email to the customer. Every subscription has its own envelope: its own
delivery, its own retries, its own dead-letter — that is, a subscription to
an asynchronous event technically is a job. **Checked by:** the contract
suite — a failing subscriber, the others delivered; its dead-letter is not
empty.


## Jobs

Handler idempotency is the rule "a retry must not double" ("transactions");
the per-user queue is "users" and appendix, item 9; queue metrics are
"observability". They are not repeated here but enter the contract suite
below.

**Retry limit and dead-letter; a poisoned job does not block the queue.**
`[taken on faith]` A job without a limit spins forever; a job that vanishes
after the limit is lost silently. One that exhausts the limit goes to the
dead-letter with the reason of the last failure. A poisoned job that fails on
every attempt does not hold up the others: retries use growing delay with
**jitter**, otherwise a recovered dependency is met by an avalanche of
simultaneous retries. **Checked by:** the contract suite — N failures →
dead-letter; the neighbouring job completes before the poisoned one's N-th
attempt; a unit test of the delay — growth and jitter. **Limit:** a human
reads the dead-letter: non-empty means an alert ("observability"), who
reviews it and when is in `docs/runbook.md`; otherwise it is the same loss,
only with a table.

**The payload carries a version and identifiers, not a snapshot.**
`[taken on faith]` The queue outlives a deploy: an old job meets new code,
and the handler accepts the current and the previous payload version;
compatibility is pinned by a test on the old payload ("external contract").
A payload older than the previous version — from the dead-letter — is not
handled "somehow": dead-letter with the reason "version", a human decides
whether to reissue or write off. The payload is identifiers, not entities:
between enqueue and run the state changes, and the handler rereads it and
checks the work is still needed — an email for a cancelled order does not go
out. **Checked by:** a test — enqueue → state change → run → no-op; a test
on the previous payload version; a payload two versions back → dead-letter.

**Lease with renewal and a job timeout.** `[taken on faith]`
A worker leases a job: a short transaction sets `locked_by` and
`locked_until` and does not hold the row in an open transaction for the
duration of the work — the transaction remains the use case boundary
("database"). When the lease expires, the queue hands the job to another
worker. A long job without renewal runs on two workers in parallel; a job
without a timeout holds a worker forever, and the queue stalls with live
metrics. A long job renews the lease with a separate `UPDATE` (heartbeat);
exceeding the timeout is a forced stop counted as an attempt. **Checked by:**
the contract suite — worker death mid-job → redelivery after the lease; a job
longer than the timeout → stopped, attempt counted. **Limit:** the timeout is
a number on the job class, not a global constant: a report and an email live
on different scales. **Trigger condition** for renewal — the first job longer
than the lease; before it, one lease for all.

**Worker shutdown returns the job.** `[taken on faith]`
A deploy sends the worker `SIGTERM`; one killed mid-job leaves it leased, the
user waits the lease period for the email, and a non-idempotent side effect
gets halfway done. The worker finishes the current job within the grace
period or returns it to the queue. **The grace period is one number from
configuration**, and it is smaller than the period after which the
orchestrator (`terminationGracePeriodSeconds`, `TimeoutStopSec`) kills the
process — otherwise the worker waits and is already gone. **Checked by:** a
test — `SIGTERM` mid-job → done or redelivered within the grace period; a
configuration test — the grace period is smaller than the orchestrator's
period from the deploy manifest.

**Interactive work does not wait for bulk work.** `[taken on faith]`
A million-row report in one queue with a password reset means the password
waits for the report. A job class declares its lane (`interactive`, `bulk`);
lanes have separate workers and metrics. **Checked by:** a linter — a job
class has a lane; metrics are per lane. **Trigger condition:** the first bulk
job; before it, one lane and one name.

A schedule (cron) is a job with one run across all instances; the rule and
the check are "state is not in the process" ("one capability"); the contract
item is below.


## Port contract suite

The queue and dispatcher port is one per system ("one capability"); there are
two adapters: in-memory for use case tests, and one real one, by stack. The
suite is not a specification of our own queue but what one **checks in the
library taken** before leaning on it: a thin adapter, and the suite runs
through it. The items are the rules above, collected into a list:

1. transaction rollback → zero deliveries; commit → at least one;
2. one job delivered twice → one effect ("transactions");
3. worker death before acknowledgement → redelivery after the lease;
4. a job longer than the timeout → stopped, attempt counted;
5. N failures → dead-letter with a reason; the neighbouring job does not
   wait;
6. a failing subscriber → the others delivered;
7. subscribers in shuffled order → the same result;
8. enqueued through one connection, visible through another;
9. two schedulers → one scheduled run;
10. a payload of the previous version → handled; two versions back →
    dead-letter;
11. two jobs of one command for one user → in order, not in parallel; other
    jobs do not wait for them ("users", appendix,
    item 9).

The in-memory adapter does not pass 3, 8 and 9 — they are about processes.
A skipped item in the report is **a separate status, not green**: a suite
where a skip looks like success checks only the in-memory adapter, and the
real one never.


## Where the rules end

- **a single-module system without background work** sets up neither a
  dispatcher nor a queue, and raises no events — the transition rule above
  starts with the dispatcher: the reaction to a fact is a call in the same
  use case. The port appears with the first piece of work the consumer's
  response must not wait for ("one capability") — whole, with the suite
  above: the suite checks the library rather than being written by hand, and
  costs a day, not a week;
- **events between modules** appear with the second module that needs the
  first one's fact ("a module does not reach inside another"); before it, an
  event with one subscriber is a call, and state transition events stay in
  the registry without subscribers — for the catalogue and the future second
  module. That is not the "catalogue of noise": the set is closed by the
  enum and held by the test, so it cannot grow by habit;
- **a broker outside the database** — not before the in-database queue hits
  a measured limit ("measurements") or a reader with no access to our
  database — another system or service —
  appears; the choice is an ADR by stack, not here;
- **a saga / process manager** — from the first use case that waits for
  events from two modules and must roll back the first on the second's
  failure; before it, one subscriber.
