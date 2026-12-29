# 9. DRY, YAGNI and ready-made solutions

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

Moved out of the root rules file: the root keeps the rule names and a link
here. Checks, limits and tags are here; **what `[verified]`, `[inherited]`,
`[taken on faith]` mean and how they are promoted is in the root file's
header**. References like "section" and "appendix, item N" point there too,
as do the checklists and the non-compliance table.


**Look for a ready-made solution first, and only then write your own · buy
over build.** `[inherited]` Before implementing any capability ("one
capability") — a search for mature libraries and, for load-bearing parts,
frameworks: in a ready-made solution the bugs have already been found by
other hands, in a home-grown one they are still to be found by ours. This is
a duty of both the human and the assistant: **a model given a task searches
for existing solutions and proposes the best ones — with a rationale and an
alternative — before writing from scratch.** It has already paid off: a
review of other people's projects cancelled our own expensive plan
(appendix, item 13).

- **maturity is checked, not assumed:** live maintenance, recent releases,
  tests, known vulnerabilities, a compatible licence, the number of eyes;
  fashionable ≠ mature, stars ≠ quality;
- **the ready-made is taken behind a port** ("architecture"): foreign code is
  the same load-bearing node, and tomorrow it may need replacing;
- **if it does not fit whole, take the ideas.** Open repositories are read as
  other people's experience: how they solved concurrency, which rakes they
  walked around, what they wrote in issues. An idea is carried over with a
  link to the source in an ADR ("documentation");
- **our own code is written where the product differs from everyone else's**
  — in the domain. A home-grown logger, cron, HTTP client or date parser is
  almost always a reinvented wheel with uncounted bugs;
- **what was found and rejected is recorded** in `docs/prior-art.md`:
  "looked at X, did not take it because Y" saves the next person the same
  loop;
- **what is removed is removed whole:** a dependency goes — its adapter and its
  wiring point go with it, and so do the port and the line in
  `docs/capabilities.md` unless another implementation uses them; what stays is
  an entry in `docs/prior-art.md` on why it was removed. A port without an
  implementation and a registry with a ghost cost more than the absence of both;
- **the version is checked at the source on the day of choice, not taken from
  memory:** the current release, its date, supported language and DBMS
  versions, deprecation notices — from the project's documentation and
  repository, not from an example in an article and not from the memory of a
  model trained on a snapshot. Starting on a two-year-old version means
  buying the migration right away. The version taken and the date of the
  check go into the ADR: a year later it will be visible what exactly went
  stale;
- **take the latest stable, not the newest:** pre-releases and a version
  released this week are other people's uncaught bugs on our project — but a fix
  for a known vulnerability is taken at once; lagging a major version is
  justified by a reason in the ADR, not by forgetfulness;
- the rule's limit is the same as YAGNI's: a dependency is also a cost
  (updates, vulnerabilities, other people's deadlines). A one-line function is
  no reason to pull in a package.

**A dependency ages even when nobody touches it.** `[taken on faith]`
The vulnerability and freshness check at selection (above) is one-off; after
that the library decays silently, and people learn of it from someone else's
breach report or on the day an upgrade is no longer possible without a
rewrite. Therefore:

- **a known vulnerability fails the build** ("workflow"): dependency scanning
  is a CI step like the linter, with the threshold set in advance,
  otherwise red becomes background. By default any known vulnerability
  fails; a project whose tool reports severity may start at high and
  critical and says so in an ADR. An exception is pointwise and written
  where the build reads it — the tool's ignore list or, where the tool has
  none, a list in the repository that the CI step filters by — with the
  reason and a date; the revision removes the ones past their date
  ("documentation");
- **updates flow, not one-off heroics:** minor ones on a schedule and in
  batches, major ones as a task with its own brief; a year's accumulated
  update becomes a project nobody starts;
- **an unmaintained dependency gets a trigger condition** ("debt"):
  "maintenance discontinued" is not "still works" but debt with a named
  replacement price;
- **checked by:** the dependency scan runs in CI, and a test that it fires at
  all — by faking a known-vulnerable version ("tests").

**A rule lives in one place · DRY.** `[inherited]` Extract on the **second**
use. Caveat: identical code ≠ one rule — two requirements that coincide in
form will diverge, and gluing them is harmful.

**Do not write ahead · YAGNI.** `[inherited]` Code without a caller raises
questions nobody can answer and takes part in every review on a par with live
code. Deleted code is restored from history in a minute — the price of
"deleted too early" is lower than the price of "written ahead"
(appendix, item 6). Does not apply to what cannot be bolted on later: module
boundaries, the permission model, the identifier format, the data schema.

---
