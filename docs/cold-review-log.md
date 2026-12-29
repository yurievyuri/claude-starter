# Cold review log

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

The procedure is in `docs/cold-review.md`. Here are the review entries.

## 2026-08-03 · document · review #1

**Warmth caveat.** The reviewer was the assistant that took part in writing
the document — a simulation of a reader without history, not a cold review
by the procedure. Such a review finds seams and missing definitions; the
author's blind spots it does not. **The number below is an underestimate
and is not a baseline.** The first honest cold review — outside the project
or by another person — is still to come.

**Questions to the author: 5.** All closed by edits the same day.

1. *Term before definition.* "Milestone" — the load-bearing word of the log
   (important milestones, a milestone with the actor) — was used eight times
   and defined nowhere. → Defined at first use in "observability".
2. *Cannot act on the text.* "The document tag linter" is required in CI and
   in the checklist, but the reader does not know whether it is an existing
   tool to find or our script to write. → Clarified: our script, written at
   the start.
3. *Term before definition.* In "transactions" — "closed by serialisation
   ('users')": the word appears for the first time, the definition is three
   hundred lines away. → Replaced with "the per-owner queue" — self-describing
   and matching the wording in "users".
4. *Cannot act on the text.* CI checks "links to the brief and plan on the
   first edit of a capability" — the link format is not specified, there is
   nothing to check with. → Specified: a file path in the commit message or
   PR description, checked by a grep on the name pattern.
5. *Contradiction between two places.* The checklist: "the review of
   existing solutions is done before our own code" — reads as once per
   project; "workflow" puts the review of ready-made solutions between the
   brief and the plan of every capability. → The checklist was rewritten:
   the file is created once, the review is per capability.

Not counted (outside the review's scope): doubts about the correctness of
the rules — those are judged by experience, not by the reader.

## 2026-12-28 · document · translation, no review

The whole set was re-issued by translation (root file, non-compliance table,
"language"). No cold review was run on the translation; the next review of
the document is the first one of this edition, and its number is not
comparable with review #1.

## 2026-12-28 · document · review #2

`mode: full` · `reviewer: model` · commit `bbf40fe` · raw output:
`docs/cold-review-runs/2026-12-28-full-document-bbf40fe.md`.

**Warmth caveat.** The runner started the reader inside the repository, so
the reader also loaded the repository's own `CLAUDE.md` and
`CONTRIBUTING.md` and said so. The number is therefore a lower bound. The
runner now starts the reader in an empty directory.

**Questions to the author: 21.** Findings: 48 — kind 6 (contradiction) 19,
kind 4 (term) 9, kind 7 (unanswerable) 7, kind 5 (reference) 6, kind 3
(check) 3, kind 2 (action) 3, kind 1 (name) 1.

Fixed, 36. The ones that changed a rule's meaning rather than its wording:

- *Contradiction.* The capability's outer test "stays red all through the
  work" while a part closed only when "the outer test is green", so no part
  but the last could close. → A part closes on its own criterion from the
  plan; the outer test turns green with the last part. Red on the
  capability's own branch is allowed; red on the main branch is not.
- *Contradiction.* `docs/events.md` had the `UnitOfWork` hand events over
  "after commit" and, two lines later, insert them "in the same
  transaction". → Events are written in the transaction; delivery starts
  after commit.
- *Contradiction.* "External first, then the database transaction" against
  "external work goes to a job after commit", with no criterion. → The
  first is for a call whose result the response needs.
- *Contradiction.* The revision ran "once a quarter or after every deploy,
  whichever is rarer", which without deploys meant never. → At least once a
  quarter.
- *Contradiction.* A document without a verification script "is deleted",
  while `docs/architecture.md` is required and has none. → The rule is
  limited to documents that mirror the code one to one.
- *Contradiction.* The checklists put the CI database and the identifier
  ADR after the first capability, though tests on the real DBMS are
  mandatory from it. → Moved to "before the first capability", with the
  `Notifier` and the metrics port.
- *Term in two meanings.* "Capability" (a mechanism and a product
  feature), "event" (a domain fact and an incoming message), "lane" (a
  suite run and a queue class), "second instance" (a second implementation
  and a second process), "pass", "protocol". → Each word now has one
  meaning or says which.
- *Reference.* The weight threshold pointed at a table row that had been
  removed; ten checks named in the rules had no row in `docs/stacks.md`;
  the cold-review prompt existed in two wordings, and the script sent the
  document wording for tasks.

Rejected, 2: "the stack columns are all still there" — by design until a
project keeps its column ("step zero"); "rules with no check named" —
already the "requirement 2" row of the non-compliance table.

Open, 10 — each needs the author's knowledge, not a rewording:

1. "fitness" and "resource descriptor" in the pass are not explained;
2. "the Composition Root exposes operations, not use cases" — "operation"
   is undefined;
3. the planted-defect rule is "paid for" in the digest and
   `[taken on faith]` in "workflow";
4. "the rhythm is checked by commit history" — by whom, and must the red
   test be a separate commit;
5. how CI recognises "the first edit of a capability";
6. headings that state a principle, not damage ("Least privilege", "Limits
   are declared", "Decisions go in ADRs" and others);
7. "a branch lives briefly" — no duration;
8. no rule says whether a code change needs a review, by whom, and whether
   a merge requires it;
9. where a developer's local database fits among the three environments;
10. intervals for the keeper's calendar, and the start date of "six weeks
    without an external release".

## 2026-12-28 · document · review #3

`mode: full` · `reviewer: model` · commit `a0ff295`, after the fixes of
review #2 · raw output:
`docs/cold-review-runs/2026-12-28-full-document-a0ff295.md`.

**Warmth caveat.** The reader ran in an empty directory, but the session
that launched it was attached to a hosted project whose instructions are
the text of `CONTRIBUTING.md`, and the reader had them. Still a lower
bound: a run from a machine with no such project attached is the first
fully cold one, and it has not happened.

**Questions to the author: 22.** Findings: 41 — kind 6 (contradiction) 16,
kind 4 (term) 8, kind 5 (reference) 5, kind 2 (action) 5, kind 7
(unanswerable) 4, kind 3 (check) 1, kind 1 (name) 1, and one finding
filed under two kinds. Not comparable with #2 as a trend: the surface
defects of #2 were gone, and the reader reached the design.

Fixed, 20: "this project" in the tag table; the task package left out
`docs/`, where most rule texts are; a snapshot of a schema "at production
volumes" that has no volume; checklist items that assume production before
the first deploy, or put the `Settings` port and the capability registry
after the code that needs them; cookies and CSRF unconditional in the
checklist; "a candidate for deletion" for a rule nobody has refuted;
whether "I don't know" blocks a part; the middleware list read as a second
place for authorisation and validation; a "synchronous" subscriber the
rules do not allow; mutation runs counted differently in the practices;
an appendix reference that did not support its sentence; named checks
without a row in `docs/stacks.md`; whether a "—" there must be written
before starting; how a project adopts the rules; where the keeper's name
goes; "load-bearing node" undefined; references by rule name not announced;
the task package described in the wrong section.

Rejected, 2: rules without a named check — already the "requirement 2" row
of the non-compliance table; scripts and skills absent from the package —
the package is the rules, the tooling is checked by its own test.

Open, 19 in this run: six of the ten left open by review #2 were found
again, and 13 are new. With the other four of review #2, **23 findings are
open in total**. The new ones:

1. the pipeline wraps a use case in a transaction, while "external first"
   wants the call made before the transaction opens;
2. a single-module system raises transition events that nobody subscribes
   to, which the same file calls "a catalogue of noise";
3. does a product feature get a line in the capability registry, and with
   which port;
4. is the owner in "multi-tenancy" a user or an organisation;
5. "consumer" is used for a caller, a piece of code and a data source;
6. "staging" is a database environment in one file and a branch in another;
7. what is on "the list of mandatory checks", and where it lives;
8. how the per-owner queue is built, and whether the queue library gives it;
9. thresholds without values: the dependency scan, the inheritance cap;
10. the project tree has no place for end-to-end tests, contract suites or
    the Composition Root;
11. `docs/findings.md` has six jobs under a rule that gives every document
    one, and only one of them has a format;
12. no single list of what a plan contains;
13. the digest plants a defect after three empty runs of "a suite, a
    review, a gate", while "workflow" does so only for reviews.

Closed later the same day, 8 — each settled by the text itself, none by a
new requirement; the wording is the assistant's and waits for the author's
eye: "fitness", "resource descriptor" and "operation" got a gloss (review
#2, items 1 and 2); the digest now says what its incident paid for, and
"workflow" covers a suite and a gate (review #2, item 3; item 13 above);
where a developer's local database fits (review #2, item 9); the external
call as a step before the transaction (item 1 above); transition events
without subscribers against "a catalogue of noise" (item 2); "staging" as
an environment, with the branch named as a branch (item 6). **15 findings
remain open**: review #2, items 4–8 and 10; this review, items 3–5 and
7–12.

Decided on 2026-12-29, 15 — the author handed the decisions to the
assistant that maintains the rules, so each is a proposal in force until
the author changes it, and every number among them is `[taken on faith]`.
Review #2: item 4 — the red failure is kept in the plan file per closed
part, or quoted in the merge request for a defect fix; item 5 — the first
edit of a capability is a new product-feature line in
`docs/capabilities.md`; item 6 — two names renamed, the other 13 recorded
as the "requirement 1" row of the non-compliance table; item 7 — one
capability, ten working days; item 8 — a new rule on code review in
"workflow"; item 10 — default intervals, and the start of the six weeks.
This review: item 3 — a line format for product features in the registry;
item 4 — a user by default, an organisation by the brief; item 5 —
"consumer" defined once, four other uses reworded; item 7 — the list is the
pass's contract suite; item 8 — the per-user queue became a rule of its
own in "users"; item 9 — any known vulnerability fails by default; the
inheritance cap is set once in the linter; item 10 — three places added to
the tree; item 11 — five named sections; item 12 — one list in "workflow".
**No findings are open.**

These decisions were then read by a separate model run that got the diff
and the rules and none of this history — not a cold review by the
procedure, a review of a change. Three rounds: 20, 11 and 8 findings, each
answered by an edit; most were about the new review rule and the per-user
queue. The edits that answered the third round have not been read by
anyone. The next cold review starts from all of them.

## 2026-12-29 · document · review #4

`mode: full` · `reviewer: model` · commit `11aa9af`, after the decisions
above and the move of "tests" to `docs/tests.md` · raw output:
`docs/cold-review-runs/2026-12-29-0452-full-document-11aa9af.md`.

**Warmth caveat.** As in review #3: the reader ran in an empty directory
and had the hosted project's instructions. A flag that drops them was
looked for and not found; the first fully cold run is still ahead.

**Questions to the author: 26.** Findings: 48 — kind 6 (contradiction) 22,
kind 7 (unanswerable) 7, kind 2 (action) 6, kind 5 (reference) 5, kind 4
(term) 4, kind 3 (check) 3, kind 1 (name) 1. The number went 21, 22, 26.
By the root's own rule that is drift, and it is recorded as such: the text
between #3 and #4 gained two rules and some forty decided passages, all
written by one hand in one day.

Fixed, 43: the 22 contradictions — among them the order of the command
pipeline, where the repository interface lives, what "from day one" means
against the checklist stages, alerts that must not depend on the queue,
what a processor may receive under the sensitive-data rule, the mutation
run in the CI list, who the presenter and the adapter are; three
references; four terms, with a short glossary in the root; six rules that
did not say what to do; seven questions the text did not answer — whose
rights a job presents to the pass, how a use case enqueues a job, when a
change becomes a capability, how a change reaches production, who owns an
open number, which wording wins between the digest and the rules.

Rejected, 2: scripts and skills are not in the package — the package is
the rules, as in review #3; the log and the raw runs are kept from the
reader on purpose, and the runs are not shipped.

Recorded as known and not met, 3: more rule names state a principle than
the 13 listed (item 32); rules with no check at all — in the root: English
everywhere, "A port per capability", "Safe behaviour is the default", "Data
crosses a boundary as a DTO", "Two names for one thing", the four rules of
"transactions"; in `docs/`: "No network calls inside a transaction", "One
build, many environments", "Infrastructure is brought up by code", "One
identity, many channels", "Flood is suppressed at the entrance", "Support
is a role", "Fix the class, not the case" (items 33 and 34). The
"requirement 1" and "requirement 2" rows of the non-compliance table point
here.

The fixes were read once by a separate model run that got the diff and
the rules: 10 findings, each answered by an edit — the lock now comes
before the pass, the presenter owns the words and the adapter the form,
the keeper of an adopted project is not the starter's author, an anonymous
caller is an actor. Those ten answers have not been read by anyone.

## 2026-12-29 · document · review #5

`mode: full` · `reviewer: model of another vendor (GPT)` · package: the
`cold-review` branch, `b07056d` (0.3.2) · raw output:
`docs/cold-review-runs/2026-12-29-external-full-document-b07056d.md`.

**Warmth caveat.** The reader had no history of the project and says that it
opened neither `main` nor this log. The package itself was not clean: the
non-compliance table quoted counts and names from review #4. That text has
left the root. By its own account this is the coldest run so far.

**Questions to the author: 154.** The reader counted every finding as a
question, so the number is not comparable with 21, 22 and 26. Findings: 154
— kind 1 (name) 12, kind 2 (action) 2, kind 3 (check) 31, kind 4 (term) 5,
kind 5 (reference) 6, kind 6 (contradiction) 49, kind 7 (unanswerable) 49.

The reader grouped them into 61 and proposed a decision for each; the
assistant that maintains the rules judged the groups against the text, and
the two argued it out in issue 1 of the public repository, with sources.
Outcome: 22 groups accepted, 25 accepted in a narrower form, 10 without an
edit, 4 deferred. The reader withdrew a claim about RFC 5545 that erratum
4271 reverses; the assistant withdrew a key lookup that came after the
external call it was meant to guard. Deferred with a reason: checks for
identifiers and money (64–65), for milestones (66, 71), a budget reserved in
advance (72), escaping in digests (148). Findings that a rule names no check
stay under the "requirement 2" row unless an edit gave it one.

The worst defects were a day old and the assistant's own: one lock for every
caller who has not logged in, and a pipeline that asked for the user's lock
before it knew the user.

The edits were read by five separate runs that got the text and no history.
Two read the whole change: 15 and 8 findings. Three attacked only the
external step and the rules around it: 6, 5 and 5. They broke two designs in
a row, both of which charged twice after a crash.

The reader of review #5 then read the result, 7 findings, two of them defects
in the scripts: the linter let a `[verified]` tag on a whole section pass,
and the review runner could package the wrong ADR. The third design still
charged twice when a right was revoked between the charge and the
redelivery. The rule was not patched but rewritten as three states of one
operation: open, started, settled. Two more runs attacked it, 5 and 3
findings, none of them a second charge. All are answered by edits; the
answers to the last three have not been read by anyone.
