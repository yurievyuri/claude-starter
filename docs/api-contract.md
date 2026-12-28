# 14. External contract · API, versioning

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

Moved out of the root rules file: the root keeps the rule names and a link
here. Checks, limits and tags are here; **what `[verified]`, `[inherited]`,
`[taken on faith]` mean and how they are promoted is in the root file's
header**. References like "section" and "appendix, item N" point there too,
as do the checklists and the non-compliance table.


`[taken on faith]` — the whole section, except "a failure is part of the
contract": that half is `[inherited]` ("security").

**Compatibility is broken explicitly and in advance.** Fields may be added;
changing meaning, type or requiredness only comes with a new version. A
silent change breaks a client that is not in this repository.

**A failure is part of the contract.** The machine error code is stable; the
text may change, the code does not. Different troubles, different codes:
"not found", "try again later", "cut off midway" ("transactions") are
distinguishable by the client; "not yours" is indistinguishable from "not
found" from outside ("security").

**Compatibility is checked by a test** against the previous version of the
contract — review does not catch it.

**Limits are declared:** body size, number of items, rate, timeout. An
undeclared limit exists anyway — it just gets discovered in production.

**Load numbers are named before, not after, the first failure.**
`[taken on faith]` Capacity computed after the fact is computed during the
outage. Expected load is a brief question, third round ("workflow"), in
three quantities: **today, in a year, at peak** — requests per second, data
volume and growth, concurrent users, size and frequency of background jobs.
"I don't know" is a legitimate answer and is recorded: it differs from
"doesn't matter" in that it gets revisited.

- **sizes are computed from the numbers:** connection pool and timeouts
  ("database"), workers and queue depth, rate limits ("users"), the declared
  contract limits above; the computation and its assumptions go in an ADR,
  otherwise in six months nobody remembers where the figure came from;
- **the alert threshold is a share of the estimate, not a round number:**
  approaching the boundary must be learned of earlier than crossing it
  ("observability");
- **the difference between the estimate and the measurement is a finding
  too:** a number without its measurement conditions is not a number
  ("measurements"), and an estimate never compared with production ages
  silently;
- **limit:** this is an order-of-magnitude estimate, not design for a peak
  that does not exist. The answer "dozens a day" is a legitimate result, and
  it changes decisions too: it forbids expensive machinery the way big
  numbers forbid naive machinery.

---
