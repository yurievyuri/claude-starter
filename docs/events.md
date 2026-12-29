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

**All three live in one seam, not in every method.** `[taken on faith]` "Before"
and "during" live at the use case boundary: a command pipeline with one ordered
list of middleware in bootstrap. The order, outermost first:

1. logging and timing, so that a refusal is recorded too;
2. decoding and boundary validation ("model and data"): the steps below need its
   identifiers;
3. the switch of the product feature ("configuration"): off — a request is
   answered "unavailable", a job goes back to the queue;
4. authentication: who is calling, `anonymous` included;
5. the lock ("users"): everything below reads the state the previous call left;
6. the idempotency key ("transactions"): is there a completed run of this caller
   under it;
7. the pass, access: right, ownership, role ("model and data"), as they are now.
   A completed run returns its outcome here, before fitness is asked — an order
   already paid would fail "payable"; ownership is not asked if that very run
   deleted the resource or handed it over;
8. the pass, fitness; only now does it issue the resource descriptor;
9. the external step, if the use case declares one (below);
10. the transaction. Ownership and fitness are read again inside it, with the
    record locked or by an update conditional on them, because both can change
    while the use case runs; it commits when the use case returns — that is
    "commit at the end of the use case" ("transactions").

A job whose operation has started (the external step, below) is not asked about
the switch, access or fitness: all it can still do is settle.

"After" is raised by the aggregate (`record(OrderPlaced)`) and handed over by
the `UnitOfWork`. Replacing the execution is a port decorator ("OOP"), visible
in the container assembly. Hooks like `Method::onBefore` / `onAfter` at
"important places" in the code make a method's behaviour a function of whoever
is subscribed today, and the method's name a contract that a rename breaks: the
control flow stops being readable from the code. **Checked by:** a linter —
calling the dispatcher is allowed only in the pipeline, in the aggregate's
`record()` and in the `UnitOfWork`; there is one middleware list in the system.
**Limit:** a product extended by third parties without access to the repository
(a CMS, plugins) is a separate capability with a hook registry, typed payloads
and a version; **trigger condition** — the first foreign extension. A method
that needs its own before/after is a use case or a port's concern.

**The external step**, part of the rule above (`[taken on faith]`), is a call to
a system without rollback ("transactions"). There are two kinds, by what a
second effect would do; the plan names the kind of each call.

**The harm can be undone or does not matter** — a folder, a draft, a second copy
of a letter: the call runs in the request as step 9, or in an ordinary job. A
crash leaves a record there without a row here, and a repeat by the caller can
leave a second one: reconciliation removes what can be removed or adopts it,
recording its key as completed — only once no run with its key is under way or
waiting for a retry, otherwise it takes a running one for a crash.

**The harm cannot be undone** — a charge, a shipment: the call is never made in
the request. The command opens an *operation* on the resource and enqueues its
job, in one transaction, and the response says "accepted". The operation holds
its identifier, sent with every call, and the inputs of the call, fixed at that
moment. A resource has at most one unsettled operation, by a unique constraint:
a second payment is refused. The operation has three states, whichever delivery
of the job moves them:

1. **open:** nothing has been sent. A command that conflicts with it, such as a
   cancellation, withdraws it in its own transaction, and the job then finds
   nothing to do; a command of another feature can do so while this one is off;
   the job withdraws it itself when the work is no longer needed or the right is
   gone;
2. **started:** set by a conditional update, committed before the first call.
   From here fitness refuses the conflicting command, and nothing withdraws the
   operation: not a lost right, not a changed resource, not the switch, not a
   dead worker. The job may call again only if the provider drops a repeat of
   the identifier, and only while the provider remembers it; otherwise one call
   is all there is. The client's own retries are off;
3. **settled:** only by the outcome of this very operation, done or refused for
   good, from any worker, a late one included. A rejected repeat — other inputs,
   expired credentials, "still in progress" — says nothing about the first call
   and settles nothing.

A started operation that may not be called again is "uncertain": its job goes to
the dead-letter, the resource stays taken, and it is settled by asking the
provider for the identifier once the call can no longer be in flight, or by a
person. **Checked by:** a crash just before the call and one just after it, then
in turn a redelivery, a second copy of the job, a revoked right, an edited
resource, a rejected repeat with a late success, a new command by another user →
never two effects at the provider, and no unsettled operation without a job or a
dead-letter entry.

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

**An aggregate state transition is an event.** `[taken on faith]` A fact
happened, but a second module or a notification cannot learn of it without
reaching into the first — and the capability gets rewritten for the sake of a
subscriber. The opposite damage is an event for nobody: a catalogue of noise. So
the boundary is named: every transition of a closed set of states ("model and
data", enum) raises an event; any other event is declared as such in the
registry, together with its subscriber. **Checked by:** a test compares the set
of the aggregate's transitions with the set of its events — a transition without
an event fails, and so does an event that is neither a transition nor declared.
**Limit:** a field change without a state change is not an event until there is
a subscriber; technical facts (a retry, a cache miss) go to the log
("observability"), not to an event.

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
Published outbox rows and idempotency keys have a horizon and deletion past it,
like the log ("observability"): a table that is only written to eats the disk.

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
dead-letter; a neighbouring job of another key ("users") completes before the
poisoned one's N-th attempt; a unit test of the delay — growth and jitter.
**Limit:** a human reads the dead-letter: non-empty means an alert
("observability"), who reviews it and when is in `docs/runbook.md`; otherwise it
is the same loss, only with a table.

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

**Expired leases duplicate work and hung jobs exhaust workers · lease, renewal,
timeout.** `[taken on faith]` A worker leases a job: a short transaction sets
`locked_by` and `locked_until` and does not hold the row in an open transaction
for the duration of the work — the transaction remains the use case boundary
("database"). The attempt is counted in the same `UPDATE` that takes the lease,
before anything runs, so a job that kills its worker is counted too; a job that
only found its lock taken or its feature switched off gives the attempt back.
When the lease expires, the queue hands the job to another worker — or, if that
attempt was the last one allowed, to the dead-letter. Completion is accepted
only from the worker that still holds the lease: one that lost it starts nothing
new, and its late acknowledgement is rejected. That is about the job, not about
the outcome of an external operation, which is accepted from anyone ("the
external step"). A long job without renewal runs on two workers in parallel; a
job without a timeout holds a worker forever, and the queue stalls with live
metrics. A long job renews the lease with a separate `UPDATE` (heartbeat);
exceeding the timeout is a forced stop counted as an attempt. **Checked by:**
the contract suite — worker death mid-job → redelivery after the lease, or the
dead-letter when the limit is one; a wait for the lock → no attempt spent; a
worker paused past its lease → its completion is rejected; a job renewed past
its first lease → one worker; a job longer than the timeout → stopped, attempt
counted. **Limit:** a call already sent to an external system is not stopped by
losing the lease, that is what its idempotency key is for ("transactions"); the
timeout is a number on the job class, not a global constant: a report and an
email live on different scales. **Trigger condition** for renewal — the first
job longer than the lease; before it, one lease for all.

**Worker shutdown returns the job.** `[taken on faith]` A deploy sends the
worker `SIGTERM`; one killed mid-job leaves it leased, the user waits the lease
period for the email, and a non-idempotent side effect gets halfway done. The
worker finishes the current job within the grace period, or stops it and only
then returns it, by the same rule as an expired lease: a last attempt goes to
the dead-letter, not to another worker. **The grace period is one number from
configuration**, and it is smaller than the period after which the orchestrator
(`terminationGracePeriodSeconds`, `TimeoutStopSec`) kills the process —
otherwise the worker waits and is already gone. **Checked by:** a test —
`SIGTERM` mid-job → done, redelivered or, on the last attempt, in the
dead-letter within the grace period; a configuration test — the grace period is
smaller than the orchestrator's period from the deploy manifest.

**Interactive work does not wait for bulk work.** `[taken on faith]`
A million-row report in one queue with a password reset means the password
waits for the report. A job class declares its lane (`interactive`, `bulk`);
lanes have separate workers and metrics. **Checked by:** a linter — a job
class has a lane; metrics are per lane. **Trigger condition:** the first bulk
job; before it, one lane and one name.

A schedule (cron) is a job with one run across all instances: one job per
planned time. The schedule stores the last planned time it has enqueued, in the
same transaction, and never enqueues that time or an earlier one again; the
job's retries are ordinary retries; the rule and the check are "state is not in
the process" ("one capability"); the contract item is below.


## Port contract suite

The queue and dispatcher port is one per system ("one capability"); there are
two adapters: in-memory for use case tests, and one real one, by stack. The
suite is not a specification of our own queue but what one **checks in the
library taken** before leaning on it: a thin adapter, and the suite runs
through it. The items are the rules above, collected into a list:

1. transaction rollback → zero deliveries; commit → at least one;
2. one job delivered twice → one effect ("transactions");
3. worker death before acknowledgement → redelivery after the lease while
   attempts remain, the dead-letter after the last one; a late acknowledgement
   by the old worker → rejected;
4. a job longer than the timeout → stopped, attempt counted;
5. N failures → dead-letter with a reason; a neighbouring job of another key
   does not wait;
6. a failing subscriber → the others delivered;
7. subscribers in shuffled order → the same result;
8. enqueued through one connection, visible through another;
9. two schedulers, together or one of them late → one job per planned time;
10. a payload of the previous version → handled; two versions back →
    dead-letter;
11. two jobs of one command for one user → in order, not in parallel; jobs of
    other keys do not wait for them ("users", appendix, item 9).

The in-memory adapter does not pass 3, 8 and 9 — they are about processes; the
real adapter must pass them, and a skip of any other item fails the build. A
skipped item in the report is **a separate status, not green**: a suite where a
skip looks like success checks only the in-memory adapter, and the real one
never.


## Where the rules end

- **a single-module system without background work** sets up neither a
  dispatcher nor a queue, and raises no events: the reaction to a fact is a call
  in the same use case. The port, dispatcher and queue together, appears with
  whichever comes first — work the consumer's response must not wait for ("one
  capability"), the first real message to a user included, or a fact another
  module needs ("a module does not reach inside another") — whole, with the
  suite above: the suite checks the library rather than being written by hand,
  and costs a day, not a week;
- **from then on every state transition is in the registry**, with or without
  subscribers — for the catalogue and the future second module. That is not the
  "catalogue of noise": the set is closed by the enum and held by the test, so
  it cannot grow by habit;
- **a broker outside the database** — not before the in-database queue hits
  a measured limit ("measurements") or a reader with no access to our
  database — another system or service —
  appears; the choice is an ADR by stack, not here;
- **a saga / process manager** — from the first use case that waits for events
  from two modules and must undo the first, already committed, when the second
  fails. Undoing is a compensating action of its own; it can fail too, and then
  a person finishes it. Before it, one subscriber.
