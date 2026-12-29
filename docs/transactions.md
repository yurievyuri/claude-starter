# 4. Transactions · Unit of Work

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

The names of these rules are in `.claude/rules/transactions.md`: Claude Code
loads that list when it opens such code. What the tags `[verified]`,
`[inherited]` and `[taken on faith]` mean is in `docs/rules.md`. A section
named in quotes is found by the map in the root file; "appendix, item N" is in
`docs/origins.md`.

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
