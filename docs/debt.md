# 17. Debt

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

**Debt has a trigger condition**, `[inherited]` otherwise it lives forever
and becomes an ornament of the register (`docs/debt.md`): "we fix it at the
third user of the file", "at the first failure on the live system".

**The price of debt is checked, not inherited.** `[inherited]` Debt with an
inflated price is indistinguishable from real debt — both look like "bearable
for now": before citing the price, recompute it (appendix, item 11); and
debt whose price cannot be named today is not debt but a habit of writing
things down.

## The register

Requirements for a row: **a price and a trigger condition**; a row without
them is invalid and is deleted at the next revision ("documentation").

Here is what was deferred deliberately. A rule that is deliberately
**violated** lives not here but in the non-compliance table
(`docs/non-compliance.md`). A missing check is debt while its tool cannot
exist yet. Once the stack is chosen, an empty cell in `docs/stacks.md` is a
review question, not a violation; a check that a checklist stage names and
that is still missing after that stage is a violation and moves there.

| debt | price today | price later | trigger condition |
|---|---|---|---|
| **Data retention** is assigned only to the log and, since 2026-09-03, to the outbox and idempotency keys (`docs/events.md`); still without a horizon: completed jobs, dead-letter, dialogue sessions, exports, backups | zero, there is no data | tables grow silently; personal data accumulates and leaves in backups ("security") | the first table written to on every request → one horizon rule for all stores |
| **Service shutdown**: a worker returns its job on `SIGTERM` (`docs/events.md`), but in-flight requests and open connections are not drained by any rule | zero on one instance | a deploy cuts a request midway; idempotency softens it but does not replace it | a second instance or the first deploy without a maintenance window |
| **Recurring jobs** (schedules): one run across instances is covered ("one capability", `docs/events.md`); a skipped run still goes unnoticed — no rule on run guarantee or on detecting a miss | zero, there are no schedules | a nightly job silently stops running | the first scheduled job |
| **Pagination by default**: a list without a limit will one day select the whole table | small, volumes are small | out-of-memory failure at production volumes; a relative of N+1 ("database") | the first list that grows with the number of users |
| **Entity change audit** — there are milestones for individual actions, no change log that outlives the entity | zero, there is no requirement | there will be nothing to reconstruct "who changed it and when" from | the first investigation or regulator requirement |
| **No code linters**: the checks the rules name for application code (`docs/stacks.md`) do not exist until a project has a stack; the starter ships only the document linter | review catches it while the team is small | as the code and the team grow, it does not | the stack is chosen → wire the checks of the kept column into CI |

Grows at revisions and at the moment a decision is deferred deliberately. A
closed row is deleted together with an entry in `docs/findings.md` if the
debt taught something, and without one if it was simply done.
