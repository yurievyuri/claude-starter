# Changelog

The version is the top entry here, repeated in `README.md`; one commit here is
one release. A change to what a rule requires raises the second number;
fixes that leave the requirements as they were raise the third. Version 1.0
comes when a real project has been built on these rules; from then on a
change that breaks an adopted project raises the first.

## 0.7.0 · 29 December 2026

A live project sends back what it has learnt about the rules:

- New rule, "documentation": an incident on a live project that concerns a rule
  becomes a field report. A new wording is proposed only after a release has
  gone out with it.
- New skill `field-report` and `scripts/field-report.py`. Drafting and checking
  are automatic; sending is not: the project's owner reads the text and submits
  it on GitHub.
- `CONTRIBUTING.md` says how a report changes a rule and its tag. The author
  approves every contribution; a release with one he has not approved is refused.
- New item before the first user: the owner decides whether reports may leave
  the project.

## 0.6.0 · 29 December 2026

The main file is 116 lines instead of 1,134. What a rule asks for has not
changed; where it is found has:

- `CLAUDE.starter.md` keeps the rules every session needs, one or two lines
  each, and a map of the rest.
- The full text of every section is in `docs/`. New files: `rules`,
  `checklists`, `language`, `architecture-rules`, `one-capability`, `model`,
  `transactions`, `oop`, `documentation`, `origins` (the former appendix) and
  `non-compliance`.
- `.claude/rules/` holds the names of the rules by area. Claude Code loads a
  list when it opens a file on the list's paths; other folder names need other
  paths, and `start-project` now has a step for that.
- The threshold of the main file is 200 lines instead of 1,200, the figure
  that the documentation of Claude Code advises.
- The linter compares the names in the main file and in the lists with the
  rules, in both directions.

Moving from an older version: your `CLAUDE.md` holds sections that are now
files. Copy the new `docs/` files and `.claude/rules/`, carry your own edits
and deletions into them, then replace `CLAUDE.md`.

## 0.5.1 · 29 December 2026

- `README.md`: what the rules do between two releases, a block of facts, and
  answers to four questions. One of them says plainly that the root is over
  five times the length Anthropic advises for a `CLAUDE.md`. Claims that went
  further than the rules do are corrected.
- The linter's test no longer depends on GNU `sed -i`.

## 0.5.0 · 29 December 2026

Versioning of the code while it is being written, and its progress,
"workflow":

- A commit at every green step; a failed step is thrown away back to the last
  commit. A closed part names its last commit in the plan.
- What is pushed is not rewritten. A branch enters the main one by a merge
  commit, without squashing, and is undone by one revert.
- Two executors at the same time have separate branches and working copies.
- The state of the work is kept in the plan file, in the section "Progress",
  and changes in the same commit as the code: for each part its state, what is
  being done now, what was tried and dropped. A new session starts from it.
- The line in `CHANGELOG.md` is written in the branch of the change, under
  "Unreleased"; the release turns it into a number.

## 0.4.1 · 29 December 2026

- `README.md`: moving to a newer version goes by the commit written at the
  top of the project's `CLAUDE.md`. The first text asked for tags, and 0.4.0
  came out without them.

## 0.4.0 · 29 December 2026

Review #5, by a model of another vendor: 154 findings in 61 groups. What a
project on these rules has to do differently:

**Calls and concurrency**

- A charge, a shipment or any effect that cannot be undone is never called
  from a request: the command opens an operation on the resource and
  enqueues its job. Once started, an operation ends only by its own outcome.
- The pipeline has ten steps in a fixed order; the switch, identity and the
  idempotency key have their place in it.
- The per-user lock covers requests and jobs alike. It no longer applies to
  callers who have not logged in: there it put every login into one line.
- An attempt is counted when the job is leased; a worker that lost its lease
  cannot complete the job.
- Ownership, not only fitness, is read again inside the transaction.

**Data and access**

- Roles are data, rights are code. A repository belongs to an aggregate.
  `Shared/` holds only what no module owns.
- A system role gives no access to an organisation's data by itself.
- A schedule in the hour lost to the clock change runs an hour later, in the
  repeated hour once.

**Operations and contract**

- An alert can be lost with the process, its record cannot. The address in a
  security milestone goes to a destination of its own.
- An API gets typed fields, not localised strings. A new required input is a
  breaking change.
- CSP is enforced before the first deploy. Production takes the artifact by
  the digest that passed staging.

**Process**

- `[verified]` needs an incident; the linter looks for a dated one.
  `docs/findings.md` is created on adoption, with the keeper's name.
- A solo review is bound to the commit it read. An edit that weakens a check
  takes a branch. Mutants are compared by identity, not by score.
- A release is a change that someone outside the team can use.

**Versions**

- New rule, "workflow": a project has a version — a tag set by CI, an entry
  in `CHANGELOG.md`, the number in the log and on the "ready" route.
- The previous version of an API works beside the new one until an announced
  day.
- `adopt.sh` writes the version of the rules into the project's `CLAUDE.md`;
  `README.md` says how to move to a newer one.

**Scripts**

- The linter reads a `[verified]` tag on a whole section too, and compares
  the version in `README.md` with the top entry here.
- `cold-review.sh` takes the path of an ADR that holds the brief and plan.

Three rules have new names. The language row has left the non-compliance
table: its trigger was a cold review of this edition. The root is 1128 lines
of 1200.

## 0.3.2 · 29 December 2026

- `cold-review.sh`: `COLD_REVIEW_PACKAGE=out/` writes the package as a
  folder, with the reader text as `README.md`, to publish as a branch and
  hand to a reader as a link. The `cold-review` branch of this repository
  is such a package; it holds no review history.

## 0.3.1 · 29 December 2026

- `cold-review.sh`: with `COLD_REVIEW_PACKAGE=out.md` it writes the reader
  text and the package to one file and runs nothing — for a reader the
  script cannot start, a person or a model of another vendor.

## 0.3.0 · 29 December 2026

Review #4 by a model reader: 48 findings, 26 questions (21 and 22 before).
43 fixed, 2 rejected, 3 recorded as known and not met.

- The "tests" section moved to `docs/tests.md`; the root keeps the rule
  names and is 1099 lines of 1200.
- The command pipeline has an order: logging and timing, the per-user
  lock, the pass and validation, the external step, the transaction.
- The pass: a job presents the rights of the user it acts for or of a
  named system actor; a caller who has not logged in is `anonymous`.
- Alerts do not go through the queue; a metric threshold and a non-empty
  dead-letter raise an `error` record.
- The sensitive-data rule has a limit: a processor the product needs
  receives what its job requires, named in an ADR.
- "From day one" means from the first code of that kind; a checklist stage
  is the latest moment.
- A change is a new capability when it gets its own line in the registry.
- The full mutation run is in the CI list; the list grows by stage.
- The root has a short glossary (consumer, Composition Root, milestone,
  checked by a fake) and says who owns a number the rules leave open.
- Repository interfaces live in `Domain/`; the presenter owns the words,
  the channel adapter the form; a use case enqueues a job through the
  `UnitOfWork`.
- `cold-review.sh` adds the ADRs a plan cites to a task package.
- Where the digest or the practices differ from the rules, the rules win.

## 0.2.0 · 29 December 2026

The 15 review findings that were left for the author are decided: 14 by an
edit, one by a row in the table of rules that are knowingly not met. Every
new number below is `[taken on faith]`: change it when it does not fit.
The decisions were read three times by a separate model run that saw only
the diff and the rules; it found 20, 11 and 8 defects, all answered by
edits. The edits of the last round have not been read by anyone.

- New rule, "workflow": a change that travels by a branch merges after a
  review by someone who did not write it — another person, or a separate
  model run without the conversation.
- New rule, "users": the per-user queue is a rule of its own, with a key
  (user and command), a path for jobs and a path for requests. The
  dialogue rules are marked as conditional.
- A branch is one capability and at most ten working days; documents and
  the project's own tooling take no branch, product and infrastructure
  code always does.
- The red test is kept in the plan file per closed part, or quoted in the
  merge request for a defect fix; a separate red commit is not required.
- CI recognises the first edit of a capability by a new product-feature
  line in `docs/capabilities.md`; a module folder without a line fails.
- The owner in multi-tenancy is a user by default, an organisation when the
  brief says so; decided in an ADR before the first migration.
- The list of mandatory checks is the pass's contract suite, run over every
  resource type registered with the pass.
- Dependency scan: any known vulnerability fails by default; exceptions
  carry a reason and a date, and the revision removes the expired ones.
- The inheritance cap is a number set once in the linter's configuration.
- Default intervals for the keeper's calendar; the six weeks without a
  release count from the last one, or from the first commit of code.
- The plan's contents are one list; `docs/findings.md` has five named
  sections; the project tree has places for the Composition Root, contract
  suites and acceptance tests; the capability registry has a line format
  for product features.
- "Consumer" has one meaning; four other uses were reworded.
- "Infrastructure is brought up by code" applies to any deployed project,
  not only a cloud one.
- Two rules renamed by their damage: the capability registry and the
  ubiquitous language. Known and not met: 13 more rule names state a
  principle, not damage (new row in the non-compliance table).
- The root is 1157 lines of 1200; nothing left it in exchange.

## 0.1.2 · 28 December 2026

- Linter: a ticked checklist item no longer fails on width; ADRs in
  `docs/adr/` are checked for language. Both have a planted case in
  `test-lint-rules.sh`.
- `docs/security.md`: an API without a browser keeps the upload rule too.
- `start-project` skill, after a third run: what else goes stale when the
  stack table is collapsed, where a kept sentence goes, when to add the
  linter to CI, which debt rows come due, one commit at the end.

## 0.1.1 · 28 December 2026

- Eight open review findings closed by wording the text already implied:
  glosses for "fitness", "resource descriptor" and "operation"; where a
  developer's local database fits; the external call as a step before the
  transaction; transition events without subscribers; "staging" as an
  environment only; the planted defect for a suite and a gate. 15 findings
  remain open.
- `start-project` skill, after a second run: commit the rules before
  changing them; what to do when a version cannot be checked; remove every
  reference to a deleted rule, not only its name in the pointer lists; keep
  a sentence of a deleted rule that still applies.
- README: the clone address.

## 0.1.0 · 28 December 2026

The first edition in English. It has not been used on a project yet.

- Rules: the root file with sections 0–18, four checklists, an appendix of
  18 incidents and the table of rules that are knowingly not met. Ten
  sections live in `docs/`: database, observability, output, configuration,
  security, users, the external contract, workflow, ready-made solutions,
  events and jobs.
- New in this edition: events and background jobs with a contract suite for
  the queue port; nine rules for web applications, mapped to the OWASP Top
  10 of 2021; named checks for the object-oriented rules.
- `docs/stacks.md`: which tool performs each named check in PHP, TypeScript,
  Python and Rust, and which names were checked at the source.
- Six skills for Claude Code: `start-project`, `brief`, `plan-review`,
  `close-part`, `rule-change`, `revision`.
- Scripts: `lint-rules.py` with `--stats`, `test-lint-rules.sh`, which plants
  defects for the linter, `adopt.sh`, which copies the rules into a project,
  and `cold-review.sh`.
- Two reviews by a model reader in a separate process: 89 findings, six of
  them repeats; 56 fixed, 4 rejected with a reason, 23 open. See
  `docs/cold-review-log.md`.
- Licenses: CC BY 4.0 for the rules and skills, MIT for `scripts/`.
- The `start-project` skill was run once on an empty project. It told the
  executor to delete the whole web application set when there is no browser
  client, against `docs/security.md`; the skill now names the three rules that
  go.
