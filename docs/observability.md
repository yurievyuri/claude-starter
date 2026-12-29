# 6. Observability · logging, notifications, health

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

Moved out of the root rules file: the root keeps the rule names and a link
here. Checks, limits and tags are here; **what `[verified]`, `[inherited]`,
`[taken on faith]` mean and how they are promoted is in the root file's
header**. References like "section" and "appendix, item N" point there too,
as do the checklists and the non-compliance table.


**Cross-cutting facilities are laid down on day one.** `[inherited]`
Logging, notifications, metrics, `correlation_id` are the foundation, not a
decoration of the finished thing: a tool that does not exist when the code
is written will not be in that code. Metrics, like the log, have
**one entry point — a port** (`[taken on faith]`, the same linter); the
first users of the port are the queue metrics ("one capability"), so the port is
set up with the first metric, not with the dashboard.

**Logging goes through the standard interface.** `[inherited]` Code depends on
the interface (the stack's standard one, `docs/stacks.md`; where the platform
has none, our own); the engine is attached by an adapter in the Composition
Root. Levels by purpose: `debug` for the developer, `info` is a **milestone**
(from here on the word means exactly "an event that must be logged"), `warning`
is degradation, `error` is a failed operation, `critical` means the service is
unhealthy.

- **direct printing in production code is forbidden** (`echo`, `print`,
  `console.log` and equivalents) — a linter catches it;
- the logger is a constructor dependency; a test on a written milestone is an
  ordinary test;
- a structured record plus fields (`order_id`, `duration_ms`), not a glued
  phrase;
- `correlation_id` is set at the entry boundary and flows into every record
  and outgoing call; an event or a job carries `causation_id` next to it —
  what produced it (`docs/events.md`), otherwise the chain cannot be
  reassembled out of the queue;
- texts are English ("language"); no secrets or personal data in the log
  ("security"): masking is in the adapter, with a test — not in the memory of
  every writer. People are written as identifiers. The one exception is the
  address in a security milestone: it goes to a destination of its own, with
  restricted access and its own retention, and is cut from the record before the
  general destinations see it; a test looks for it there.

**One log channel; behaviour by decorators · OCP.** `[inherited]`
Destinations compose without knowing about each other:

```
Contextual(correlation_id, version) → Threshold(level) → Composite[
    stdout/file,  log collector,  Alerting(level ≥ error) → Notifier ]
```

**Important milestones are logged without exception.** `[inherited]` The
minimum: start/stop and version; entry and exit of every operation (who,
what, outcome, duration); every state change — what, whose, how much; every
failure — with the step it was cut at ("transactions"); every external call;
every protection that fired. The check: **what happened can be reconstructed
from the log without reading the code or accessing the database.** The
reverse is a rule too: a log that everything gets written to cannot be read.

**Notifications have one entry point, from day one.** `[inherited]` A `Notifier`
port with a "to the log" implementation for the development period — otherwise
the code grows `TODO: notify`. `Notifier` is the last mile shared by the two
kinds below: an alert to an engineer and a message to a user both reach a person
through it; what differs is what triggers them. A message to a user is sent
outside the transaction, through the queue ("one capability"): the first real
one is the first work a response must not wait for, so the queue port appears
with it (`docs/events.md`), and until then `Notifier` writes the message's key
to the log — not its text and not the recipient. An alert does not take the
queue: `Alerting` hands it to `Notifier` directly (below). Alert only on what a
human is obliged to react to: a noisy alert gets switched off in the first week
and becomes worse than none — the same rule as for a check that fires on false
positives ("security").

**Technical alerting hangs off the log, not written separately.**
`[taken on faith]` `error`/`critical` is already a declaration of "must be
known"; a second mechanism with the same meaning is a sprawled capability ("one
capability"). Alerting is the `Alerting` handler in the chain (the diagram
above), not a notifier call next to the log write. Mandatory: suppression of
repeats by key, rate limiting, sending outside the request and not through the
queue: an alert about the database or the queue must not depend on them. The
record leaves the process first — standard output or the collector — and only
then does the same process send the alert: after the response, or after the job
or the scheduled run where there is none. A process that dies in between loses
the alert, not the record. That is the loss window; a collector that raises
alerts from the records has none, and takes the sending over where an alert must
not be lost. **Checked by:** a test — the process is killed between the record
and the alert, in a request and in a job: the record is there. A metric
threshold and a non-empty dead-letter reach a person by the same path: the check
that notices them writes an `error` record. An alerter that fails the operation
or recursively writes about its own failure is more dangerous than none.

**User notifications never go through the log.** `[taken on faith]` "Order
shipped" is a domain event (`docs/events.md`): delivery guarantee, history,
retry, localised text ("language"). The only thing they share is the last
mile — the channel adapter. The boundary: **to an engineer about a failure —
the log; to a person about their business — a domain event.** Mixing them up
means sending customers stack traces or losing the order email when the log
level changes.

**The log has a growth limit and a retention period.** `[taken on faith]`
A log that is only written to one day eats the disk — and takes down not
itself but the whole service, at the busiest hour, when it writes the most.
So writing has a limit (rotation by size and time, compression of the old,
deletion past the horizon), and the horizon has a number, not "until it gets
in the way".

- **the limit is declared, not inherited from system defaults:** an unset
  limit equals infinity, like an unset timeout ("database");
- **the retention period is assigned by the record's purpose:** debug — days,
  milestones and failures — weeks to months, what is needed for
  investigations — on demand, and that is no longer a log but an archive
  behind a port ("configuration");
- **the period is also a data requirement:** the log accumulates
  identifiers, traces of people's actions and whatever masking missed
  merely by running and goes into backups; eternal storage makes the
  leak eternal too ("security");
- **the place the log lives is not the service's directory** ("one
  capability"): a log collector or standard output, rotated by the
  environment;
- **checked by:** a run with a limited disk — the service survives the
  overflow and keeps working; no record older than the horizon exists.

**Metrics have a mandatory minimum and a limit on distinctions.**
`[taken on faith]` The port is set up with the first metric (above), but an
empty port measures nothing. The minimum, per operation and per external
call: rate, failure share, duration **in percentiles, not averages** (the
average hides the tail, and complaints come from the tail), saturation of a
resource with a declared ceiling ("configuration"); for the queue — depth,
age of the oldest job and dead-letter, per lane (`docs/events.md`).

- **a metric is about the set, the log is about the case:** an order
  identifier, a `correlation_id`, an arbitrary string from outside in a
  metric label kill the store — there are as many series as the product of
  all label values. "Which one exactly" is answered by the log, not by the
  metric;
- **the set of a label's values is declared in advance** (route, response
  code, queue name): an unbounded label is the same unbounded write as a log
  without rotation, and is cured the same way — by a limit, not by hope;
- **alerting on a metric follows the alerting rule** (above): only what a
  human is obliged to react to; the threshold is a share of the estimate
  ("external contract");
- **checked by:** the set of values of every label is finite and declared in
  code — a linter or a test; a dashboard does not count as a check, nobody
  looks at it at three in the morning.

**The chain does not break at a process boundary.** `[taken on faith]`
`correlation_id` is born at the entry (above) — this is about it surviving
boundaries: a queue job carries it in the payload ("one capability"), an
outgoing call in a header, a scheduled job spawns its own and records the
reason for the run. The chain breaks precisely at these seams and
unnoticeably: the records exist, there is nothing to link them with, and the
investigation turns into matching by time.

- **distributed tracing by trigger condition:** a second process on the
  critical path or the first load-bearing external node. Before that, a
  cross-cutting identifier and a structured log are enough; spans would be
  written ahead ("DRY, YAGNI and ready-made solutions");
- **the sampling decision is made at the root and passed on:** sampling decided
  by every node separately gives fragments instead of traces. A decision made at
  the start cannot know about a later failure, so failures are kept in the log,
  always; keeping their traces whole needs a decision at the end (tail
  sampling), and even then late spans get lost;
- **a trace is the same data:** retention period, ban on secrets and personal
  data — as for the log (above, "security");
- **checked by:** an end-to-end test — a request that produced a job and an
  external call is found by one identifier in all three places.

**The observability store is a replaceable adapter and does not share the
fate of what it observes.** `[taken on faith]` A cloud service or our own
store is an adapter decision, made in an ADR by the "ready-made first" rule
("DRY, YAGNI and ready-made solutions"); the code sees only the log, metrics
and trace ports and knows nothing of the choice — otherwise a change of
vendor becomes an edit across the whole code.

- **our own is not in the production database:** the data shape is
  different (time series, append-only, deletion by horizon), and above all
  the load peak hits exactly when measurements are needed, and a database
  crash would take the diagnostics of its own crash down with it. A separate
  store suited to the shape;
- **our own is justified while it is simpler than the bought one:** a table
  with aggregates and a horizon is a legitimate choice for small volumes; our
  own collector, indexes, downsampling and panels are already a product that
  would have to be maintained instead of ours;
- **cloud means sending outside:** logs and traces carry personal data, so
  they obey the sensitive data rule ("security"); spend is a metric with a
  ceiling (below); the price of leaving is named in advance, as for any
  load-bearing third-party service ("architecture");
- **raw points age into aggregates:** the retention horizon for details is
  shorter than the horizon for summary series, otherwise the store grows like
  a log without rotation;
- **checked by:** with the observability store unavailable, the service
  keeps working — measuring does not fail the measured, as the alerter does
  not fail the operation (above).

**Spend is a metric with a ceiling, not a bill at month end.**
`[taken on faith]` *Applies if resources or calls are paid.* Where capacity
is elastic, a mistake does not hit the hardware but buys itself a
continuation: a retry loop, a queue storm or a forgotten cache bypass spend
money exactly until someone looks at the bill. So: spend and the number of
paid calls are metrics; the threshold is a share of the budget, by the same
rule as for load ("external contract"); a paid call has a rate limit like
any other ("users").
A ceiling learned of from the bill is not a ceiling.

**Health is a route, not a guess.** `[inherited]` "Alive" and "ready to
accept" are two different routes, set up at once. **"Ready" answers for its
own start-up, not for the health of dependencies** (`[taken on faith]`): the
configuration is parsed, the migrations are compatible, the pool is created
— and not a single network call in the handler. Otherwise a shared
dependency's failure takes the whole fleet off traffic, removing the degraded
response along with it; a dependency's degradation is a metric and an alert,
not a stop of intake, and a test of the route pins that. The check costs no
more than what it checks and asks the user for nothing (appendix, item 5).

---
