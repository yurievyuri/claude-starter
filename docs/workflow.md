# 15. Workflow · brief, plan, git, review, CI

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

Moved out of the root rules file: the root keeps the rule names and a link
here. Checks, limits and tags are here; **what `[verified]`, `[inherited]`,
`[taken on faith]` mean and how they are promoted is in the root file's
header**. References like "section" and "appendix, item N" point there too,
as do the checklists and the non-compliance table.

The brief and the plan review are also packaged as skills
(`.claude/skills/brief`, `plan-review`), and closing a part ("tests") as
`close-part`; where a skill and the rules differ, the rules are right.


**Code does not start until the brief is done.** `[taken on faith]`
An assumption never asked as a question becomes code that is a pity to throw
away: arguing with what is written costs more than arguing with an intention,
and the one arguing is wrong in advance.

- questions come with 2–4 answer options plus "other": choosing is faster
  than composing, and the options show the forks;
- **the order of questions is fixed: an early answer changes the set of later
  ones.** Something asked out of turn gets asked again — the identifier format
  before it is known who sees the resource is asked in vain. Three rounds; the
  next does not start until the previous is closed — every question answered or
  recorded as open:
  1. **why and for whom:** the task, the consumer, what counts as "done" and
     **by which sign it will be visible that it went badly**. The failure
     criterion is assembled here, before the plan: one invented afterwards is
     always green;
  2. **the shape of the world:** entities, their plurality ("model and
     data"), ownership and who sees what ("users"), and for each one —
     **where the data comes from and who owns it:** us (then our schema and
     our rules), an external system (then a port and an anti-corruption
     layer, "architecture"), the user (then untrusted input, "security") or
     a transfer from a previous system. For data not our own: format and
     volume, update frequency, who is the source of truth on mismatch, what
     to do when it is unavailable and whether it can be asked again. A source
     discovered after the plan rewrites the model: foreign data arrives
     dirty, incomplete, delayed and in foreign units — properties that data we
     invented ourselves does not have;
  3. **the shape of the solution:** channels and consumers, module
     boundaries, identifier format ("database"), the switch, kinds of tests,
     **expected load — today, in a year, at peak** ("external contract"), the
     target environment with its ceilings and **the third-party services we
     stand on** ("configuration", "architecture").

  Rounds 2–3 are the very minimum that **cannot be bolted on later** ("DRY,
  YAGNI and ready-made solutions"); the rest is found out along the way;
- **no assumptions:** an unanswered question is recorded as open, and the
  part that hangs on it does not start ("tests"). "I don't know" is a
  legitimate answer and is recorded as open like any other: it blocks only
  the part that hangs on it and, unlike "doesn't matter", gets revisited;
- **switching off is a brief question (third round):** for a new capability —
  where the switch is, what the user sees when it is off and what happens to
  its data ("configuration"); the answer goes into the plan's first part, not
  into "we'll add it later": what grew in without a switch is no longer
  substantially cheaper than surgery;
- **tests are a brief question (third round), not a default decision:** at
  the start of a block of tasks the model proposes kinds from the palette
  ("tests") — which risk each removes and which condition has fired, as
  answer options. Among the options there is always **"auto-select"**: the
  choice is entrusted to the model. Delegation is an answer, not silence:
  what was auto-selected goes into the plan with named risks just the same
  and passes its review; a kind chosen silently is the same assumption as a
  schema chosen silently;
- this is the assistant's duty, like searching for the ready-made: a model
  that starts with code passes its assumptions off as requirements.

**The design is drawn before the plan if the capability spans more than one
module or adds a load-bearing node.** `[taken on faith]` The plan answers "in
what order", the design "how it is built". Without the second, the architecture
forms after the fact from whatever was written first, and gets reworked together
with the code. Trigger condition: the capability touches more than one module or
introduces a load-bearing node (storage, queue, external system); any other does
not need it, the plan copes. The content is a page, not a document: components
and their boundaries, the ports between them, the data flow, transaction
boundaries ("transactions"), what happens when each node fails. It lives in
`docs/architecture.md`; the decision goes in an ADR. **It has no gate of its
own:** it is part of the plan and is reviewed together with it — otherwise one
more gate gets added to the gates.

**The plan is written before the code and reviewed from three angles, not
three times.** `[taken on faith]` The whole order: clarifications → brief →
review of ready-made solutions → design (by the condition above) → **plan**
→ its review → code. The ready-made is searched for before the plan: a
library found before changes the whole plan, one found after changes only
the conscience. A plan accepted at first glance has usually been read, not
reviewed.

Reviews differ by **angle**, not by count — a second pass with the same eye
inherits the blind spot of the first. **The reviewer is not the author:**
angles 1 and 3 are another person or a separate run that did not see how the
plan came together; an author reviewing their own plan confirms what they
understood, and the tests of an edit's author inherit its blind spot (the
same reason as the repeated review of an edit below). An executor reviewing
itself is theatre, not a gate:

1. **against the brief:** every question is closed or named as blocking;
2. **against the rules, cold** (the package and the order are in
   `docs/cold-review.md`; the discussion history is not passed on, otherwise
   the review becomes a confirmation): which rules the plan violates; a
   violation is either removed or goes to the non-compliance table;
3. **as the adversary:** what cannot be bolted on later, what costs more than
   it looks, where else this shape occurs.

The plan holds the following, and nothing else is required of it:

- the order of parts, each with a **closing criterion** and the kinds of
  tests chosen for its risk ("tests");
- the irreversible decisions, listed separately;
- the switch, in the first part ("configuration");
- which facts (events) the capability produces (`docs/events.md`);
- for a capability with several surfaces, the table "surface × application
  state" ("tests");
- a link to the design, when its condition above has fired;
- as the work goes: the section "Progress" (below), the traces of the reviews
  and, for each closed part, the new tests' failures from before the code and
  the surviving mutants with a reason ("tests").

Without closing criteria a plan is a list of intentions.

- **limit:** the brief and the plan are per capability, not per edit — a
  change is a new capability when it gets its own product-feature line in
  the registry, that is, it can be switched off on its own; a new use case
  inside an existing feature is an edit; but
  what cannot be bolted on later always requires them, even in a ten-line
  edit. Three angles, not three rounds: a fourth review with the same eye
  teaches the team that review is a formality;
- an edit of the plan's decisions, order or criteria after review is reviewed
  again, including the edit itself; adding progress, review traces, red failures
  and mutants is not such an edit;
- **checked by:** both are artifacts (`docs/brief-*.md`, `docs/plan-*.md` or
  ADR sections) with traces of the reviews; surviving mutants with a reason
  ("tests") go there too. A verbal brief is indistinguishable from a missing
  one a week later.

**A branch lives briefly; a commit does one thing.** `[taken on faith]` The
message explains **why**, not retells the diff. "Briefly" is one capability and
at most ten working days: the branch carries the capability's parts as commits,
takes in the main branch daily, and merges when the outer test turns green
("tests"). **Checked by:** a scheduled CI job lists the branches older than ten
working days; each is a finding for the keeper — the capability was too large
for one brief. **Limit:** documents and the project's own tooling — rules, CI,
tool settings — take no branch, unless the edit removes or weakens a check
(below); product and infrastructure code always does, even when nothing visible
changes. How a merged change reaches staging and production — a branch, a tag or
a pipeline stage — is the project's choice, written in an ADR and
`docs/runbook.md`; the rules require only that production gets what passed
staging ("database").

**One wrong step costs the whole day's work when there is nothing to return to ·
a commit at every green step.** `[taken on faith]` A model executor rewrites ten
files in a minute; without a commit before it, the working version is gone
together with the failed one. The step is the smallest: the red unit, its code,
green — commit, push ("tests"). A step that did not work out is thrown away back
to the last commit and begun again, not patched on top. The message's first line
says what changed, the body says why and names the part of the plan or the
defect; the branch is named after the capability in `docs/capabilities.md`, a
fix — after the defect. **Checked by:** a closed part in the plan names its last
commit ("Progress", below), and CI fails when that commit is not in the branch;
a part closed by a single commit is a question to its report. **Limit:** a
commit is a point to return to, not a claim that the part is done; a trial that
will be thrown away needs no message beyond "trial" and is not merged.

**A rewritten history takes away the way back.** `[taken on faith]` What is
pushed is not changed: no amend, no rebase, no force push — the review, the
progress log and the other executor refer to commits by their hash. The main
branch comes into the capability's branch by a merge. A mistake is undone by a
new commit, `git revert`.

- **The branch enters the main one by a merge commit, not squashed:** the parts
  stay readable, and the whole capability is undone by one revert of that merge.
  The search for the commit that broke something goes along the main branch
  first (`git bisect --first-parent`): a branch may hold red commits, the main
  one does not.
- **A revert returns the code, not the data:** the file of a migration that has
  already run is taken out of the revert (`git revert -m 1 --no-commit`, then
  the file is restored), otherwise the next deploy fails on its absence; what it
  did is undone by a new migration ("database"). In production the switch is
  tried first ("configuration"), the revert second.
- **A reverted branch does not come back by merging it again** — git considers
  it merged; the revert itself is reverted.
- **Checked by:** the host forbids force pushes and deletion on the main branch,
  forbids force pushes on the others, and allows only merge commits into the
  main one.
- **Limit:** a secret that got into history is revoked first ("security");
  cleaning the history after that is the owner's decision, announced to everyone
  who has a clone.

**Two executors in one directory overwrite each other's work.**
`[taken on faith]` Each executor, human or model, has their own branch and their
own working copy (`git worktree`, in an ignored folder of the project), and the
parts given out at the same time do not touch the same files: a conflict of
meaning merges without a conflict of text. What they share — a port, a schema,
an event — is merged into the capability's branch first, and only then is the
work divided. **Checked by:** git does not check out one branch in two working
copies, and CI runs on the merged result, not on each branch alone. **Trigger
condition:** the second executor at the same time.

**The next session starts from guesses when the state of the work lives in a
conversation · the progress log.** `[taken on faith]` A conversation ends, is
compressed or belongs to someone else; the next executor redoes what is done and
tries again what has already failed. The state is kept in the plan file, in a
section "Progress", and changes in the same commit as the step it describes:

- **a heading for each part, and its executor writes only under it:** two
  branches then meet without a conflict. The state — not started, in progress,
  closed or blocked, and what it waits for. "Closed" is written by a commit of
  its own, documents only, that names the last commit of the code: a commit
  cannot name itself;
- **now:** one or two lines — what is being done, what the next step is, what is
  red and why. Rewritten each time, not appended;
- **tried and dropped:** what did not work, with the reason and the evidence —
  an error, a number. This is the only list that grows: the diff does not show
  it. A decision goes in an ADR, an incident in `docs/findings.md`; here there
  is a link.

A session starts by reading "Progress" and comparing it with the branch: `git
log`, `git status`. Where they differ, git is right and the section is corrected
before any code. It ends, or stops halfway, with "now" updated and everything
pushed. **Checked by:** CI on a branch of the capability fails when its own
commits (`git log --first-parent --no-merges`, so that taking in the main branch
does not count) change product code and the plan is untouched, and before the
merge into the main branch when a part is not closed; a separate run given only
the repository names the next step, and a wrong answer is a finding about the
section. **Limit:** it is not a diary — what a commit already says is not
retold. Work without a plan, a fix or a small edit, has the commit messages and
the merge request's description for its log; after the merge the section is not
touched.

**A commit is not done until it is pushed.** `[inherited]` What exists only
on this machine exists until the first disk failure; pushing is part of the
edit.

**Green CI is the condition for merging.** `[inherited]` In CI: the build,
linters (including the architecture one, "one capability", and the ban on direct
printing, "observability"), types, tests, the full mutation run ("tests"),
migrations ("database": the second run from the moment a production environment
exists), secrets ("security"), the contract check against the document
("documentation"), the document linter (root header, "origin tags"), links to
the brief and plan on the first edit of a capability — recognised by a new
product-feature line in `docs/capabilities.md` in the diff (a mechanism's line
asks for nothing); the commit message or PR description then carries the path of
the brief and of the plan, or of the ADR that holds them, checked by a grep on
the name pattern; a feature added inside an existing module without a line
escapes this, and only the reviewer's first question catches it. A check that
can be skipped will be skipped on the worst day. The list grows by stage: a
check enters CI no later than the checklist stage that names it. Red CI on the
main branch is fixed before continuing; a capability's outer test may stay red
on its own branch until its last part ("tests").

**Nobody can say what is running or what has changed since · the project's
version.** `[taken on faith]` An error in the log that does not lead to a commit
is investigated in the wrong code. Every release has one number, taken from the
top numbered entry of `CHANGELOG.md`; CI puts the tag on the commit it builds
and writes the number and the commit into the artifact, nobody types them in by
hand. A number that did not pass staging is not used again.

- **The number tells the consumer what to expect:** the first digit — something
  they rely on is broken, the second — something new, the third — a fix. A
  product that promises nobody a contract, or deploys on every merge, may use
  the date and the commit instead; its `CHANGELOG.md` then goes by date, with an
  entry only for what a user will notice, and CI asks for none.
- **The entry says what changed for the user** and what to do when upgrading, a
  manual step or a new setting; it is not a list of commits. The line is written
  in the branch of the change itself, under "Unreleased"; the release puts a
  number in place of that word, the highest one its lines require. Collected on
  the day of the release from memory, it misses the breaking change.
- **The version is visible** in the start milestone and in every log record
  ("observability"), and in the answer of the "ready" route, but only to a
  caller with the deploy's own token: a probe needs the status alone, and a
  stranger learns which known holes to try.
- **It is not the version of the contract, the schema or a payload:** each of
  those has its own ("external contract", "database", `docs/events.md`).
- **Checked by:** a merge request with product code and no new line under
  "Unreleased" fails, unless its description says "not visible to the user" (a
  product that goes by date has neither the section nor this check); CI does not
  build a release whose number has no entry, or whose tag already stands on
  another commit (a repeated run on the same commit goes on); after a deploy the
  smoke test compares the version that the "ready" route returns with the one
  that was sent.
- **Trigger condition:** the first deploy; before it, the commit is enough.

**An unreviewed change carries its author's blind spot into the main branch.**
`[taken on faith]` The author reads what they meant, not what they wrote — the
reason a plan is not reviewed by its author (above). A change that travels by a
branch merges after a review by someone who did not write it: another person, or
a separate model run that gets the diff, the author's report (below) and, for a
capability, the brief and the plan — and none of the conversation. The reviewer
answers three questions: does it do what was asked (the plan's part with its
recorded red failures, or the defect with the red failure quoted in the
description), where else does this shape occur, what does the report say was not
run. **Checked by:** with two people, the host requires one approval on a merge
request into the main branch and drops it when the diff changes; for one person
with a model executor, the host requires no approval, and instead CI requires a
line `Reviewed-by-run:` in the description with the commit reviewed, what ran
and what it found — a commit that is not the last one fails. **Limit:** an edit
that takes no branch (the next rule) is not reviewed before the push: it uses
the host's bypass for named people, and the revision lists those pushes — one
that carried product code is a finding ("documentation").

**The check is proportionate to the edit's weight.** `[inherited]` An edit
without executable code — a document, a comment, already-covered configuration —
needs no test run: an extra run is not caution but noise hiding the signal of
the needed ones (appendix, item 16). The route is by weight too: an edit with
nothing to show on staging (rules, CI, tooling) goes straight to the main branch
— a mixed one, and one that removes or weakens a check, takes a branch —
otherwise it gets stuck where nobody looks; CI runs on that push all the same,
and red is fixed before anything else. Tool traps that give false results
(escaping, config by line numbers, blind `git add`) are in `docs/practices.md`
(appendix, item 18).

**A review with no findings is either honest or blind — a fake tells which.**
`[taken on faith]` A review costs time, as a test costs a run: the ritual of
review burns the same as the ritual of tests. An empty result is ambiguous: it
got clean — or the reviewer got used to it and skims. Three reviews of one kind
in a row with no findings are the trigger condition, counted at the revision
from the plans, the merge requests and the cold-review log: a known defect is
planted in the next one ("the check is checked by a fake", "tests"); a suite or
a gate that stays empty three times is treated the same way. Found — the review
is alive, the frequency can be thinned: clean because it is clean; not found —
the review has gone blind, the angle is fixed, the review is not cancelled. For
this count a finding is what changed the plan or the code; a remark for the
record is the same empty result, only more expensively dressed. The record of a
review keeps every reported finding, the rejected ones too. Whoever plants is
not the reviewer: with one person and a model, one plants and the other reviews.
The defect lives on a branch that is never merged; in a revision of the rules it
is a rule copied with its check removed.

**The report names what was checked, not what was inferred.** `[inherited]`
"The tests passed" and "it works" are different statements; gates that were
not run are not claimed, a plan is not passed off as a result. The summary
names the residual risk: "checked X, did not check Y, Y is covered by Z" —
that is better than a green tick (appendix, item 14).

**Fix the class, not the case.** `[inherited]` After every edit: **where else
does this shape occur?** "Fixed here" without "and where else is it the
same" is half the work (appendix, item 10).

**A review applies to a version of the code, not to the code.** `[inherited]`
After an edit in places about security, ownership, concurrency or time — the
review is repeated, **including a review of the edit itself**: fixes of
findings regularly turn out defective themselves, and the tests of the edit's
author inherit its blind spot.

**Every fix has a test that failed.** `[taken on faith]` A fix without a test
that was red is hope, not a fix. **Limit:** this is about behaviour that
executes; a fix in a document is shown by the document's own check.

---
