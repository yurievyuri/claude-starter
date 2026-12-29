# Claude Starter: CLAUDE.md rules for Claude Code

Imagine you tell an AI executor to "keep the domain independent of
infrastructure". It agrees, and an hour later it imports the database client
straight into a use case, because that was faster. The rule said what to
value. It didn't say what breaks, or what stops it.

Claude Starter is a set of engineering rules for Claude Code, ready to become
your project's `CLAUDE.md`. A rule here is named by the damage it prevents,
not by a principle, and says what catches that damage. Not every rule gets
there yet: at least ten names still state a principle, and some rules rest on
review alone. The rules come with the documents they point to, seven skills that
run their procedures, and a linter that keeps the rules themselves intact.
Claude Starter doesn't write your code linters, and nobody has measured yet
whether projects built on it go better.

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

**Current version:** 0.7.0, 29 December 2026. See [what changed](CHANGELOG.md)
and [how to change a rule](CONTRIBUTING.md).

## What changes in a rule

| Topic | A rule named by principle | The same rule here |
|---|---|---|
| Events | Publish events reliably. | **Events and jobs leave after commit, by one path.** Delivered before commit, the subscriber gets an email about an order that does not exist. The check: a contract test, rollback → zero deliveries, commit → at least one. |
| Module boundaries | Keep the domain independent of infrastructure. | **A module boundary is held by a check, not by an agreement.** Dependencies point inward only, and a violation fails the work before merge: the compiler, or an architecture linter in CI. |
| Tests | Write tests first. | **Red before green, and the red must be seen.** A test that never failed may have copied the mistake of existing behaviour. |

The right-hand column is shortened from [`docs/`](docs/). Each rule also
carries an origin tag, so you know how expensive it is to argue with:

| Tag | Where the rule comes from |
|---|---|
| `[verified]` | An incident in your own project, with an entry in `docs/findings.md` |
| `[inherited]` | A mistake paid for on an earlier project. The appendix lists 18 incidents; 16 of the 54 inherited rule paragraphs link to theirs |
| `[taken on faith]` | General practice that nothing of ours has confirmed yet |

## Put it into your project

You need Python 3, bash and git. The skills and the cold review also need
Claude Code.

1. Clone this repository and run the script with the path to your
   project:

   ```sh
   git clone https://github.com/yurievyuri/claude-starter
   claude-starter/scripts/adopt.sh your-project
   ```

   It copies the main file as `CLAUDE.md`, the `docs/` folder, the rule lists
   in `.claude/rules/`, three scripts, the skills and the two licence notices,
   and writes the version of the rules at the top of `CLAUDE.md`. It
   overwrites nothing: if one of those files already exists, it stops before
   copying anything.

2. Open your project in Claude Code and call the `start-project` skill. It
   asks for your stack, records it, keeps your columns in
   [the table of tools](docs/stacks.md), points the rule lists at your folders and
   walks through "Step zero" and then "Before the first line": six items, about
   half a day by our estimate, not counting "Step zero".

3. Add the document linter to your CI:

   ```sh
   python3 scripts/lint-rules.py
   ```

Without Claude Code, do step 2 by hand: ["Step zero" and "Before the first
line"](docs/checklists.md) are checklists.

### Move to a newer version

Nothing updates by itself: your project has deleted rules it doesn't need and
changed others, and a script would undo that. The version you have is at the
top of your `CLAUDE.md`, with the commit it came from in brackets. In your
clone of this repository, put that commit in place of `e5a6a57`:

```sh
git fetch
git diff e5a6a57 origin/main -- CHANGELOG.md CLAUDE.starter.md docs scripts .claude
```

Read the `CHANGELOG.md` part of the diff first. Carry over what you want,
change the version and the commit at the top of `CLAUDE.md` and run the
linter. You can give this to Claude Code: "move our rules to the newer version
by this diff, keep our deletions and edits".

### Send back what your project has learnt

No project has been built on these rules yet, so an incident on yours says more
about a rule than any review. When one is written in `docs/findings.md`, Claude
Code drafts a field report: did the rule hold, fail, do the damage itself, or was
there no rule? A new wording is proposed only after you have made a release with
it.

`scripts/field-report.py` checks the draft and prints a link to a filled-in
GitHub issue. It sends nothing. You read the text and submit it, because the page
is public and the script can't recognise your clients' names. To switch reports
off, write "Field reports: off" in `docs/findings.md`.

The author of the rules approves every contribution himself; nothing gets in
automatically. What happens to a report is in
[the contributing guide](CONTRIBUTING.md).

## What you get

| Part | What it is |
|---|---|
| [`CLAUDE.starter.md`](CLAUDE.starter.md) | The main file, 116 lines, loaded in every session: the rules that are broken first and a map of the rest |
| [`.claude/rules/`](.claude/rules/) | 18 short lists of rule names. Claude Code loads a list when it opens a file of that kind: a migration, a test, a domain class |
| [`docs/`](docs/) | The full text of the rules in 19 sections, from language to measurements, plus events and jobs; checklists for four stages; 18 incidents from earlier projects; a table of the rules that are knowingly not met |
| [`docs/stacks.md`](docs/stacks.md) | Suggested tools for the named checks in PHP, TypeScript, Python and Rust. Most names were checked at the source on 28 December 2026; the file lists those written from memory. A dash says that no stock tool was found |
| [`.claude/skills/`](.claude/skills/) | Six skills, listed below |
| [`scripts/lint-rules.py`](scripts/lint-rules.py) | The linter for the rules themselves |
| [`scripts/cold-review.sh`](scripts/cold-review.sh) | A review by a reader with no history of your discussions |

The rules cover architecture and module boundaries, data at the boundary,
transactions, tests, security for web applications, users and roles, and
the way work is planned and reviewed.

They also cover the hours between two releases, in [the workflow
rules](docs/workflow.md):

| What goes wrong | What the rules ask for |
|---|---|
| A session ends, and the next one repeats work that is done or already failed | A "Progress" section in the plan file: the state of each part, the next step, what was tried and dropped. It changes in the same commit as the code |
| One wrong step takes the working version with it | A commit at every green step; a failed step is thrown away, not patched |
| Two assistants overwrite each other's files | A separate branch and working copy for each |
| Nobody can tell which code is running | One version number per release, a tag set by CI, the number in the log |

## Claude Starter: facts and figures

Checked on 29 December 2026, version 0.7.0.

- **What it is:** Claude Starter is a free set of engineering rules for Claude
  Code, written by [Yura Yurev](https://yurev.uk/). The texts are under
  CC BY 4.0, the scripts under MIT.
- **Size:** the main file, `CLAUDE.starter.md`, has 116 lines and loads in every
  Claude Code session. Lists of rule names load by the path of the opened file.
  The full text of the rules, about 2,700 lines in `docs/`, is read in parts.
- **What it needs:** Python 3, bash and git. The skills and the cold review
  also need Claude Code.
- **Stacks:** Claude Starter names a tool for its checks in PHP, TypeScript,
  Python and Rust where a stock tool was found. Some names were written from
  memory, so check them before you choose. Claude Starter doesn't install or
  configure the tools.
- **Time to start:** the "Before the first line" checklist in Claude Starter has
  six items. Half a day is the author's estimate; nobody has timed it.

## Skills

Describe the task in your own words, or call a skill by name.

| Skill | When you need it | What you get |
|---|---|---|
| `start-project` | The rules were just copied into a project | A recorded stack, and a report of which "Before the first line" items are done and which are open |
| `brief` | A new capability, before any code | `docs/brief-<capability>.md` from three rounds of questions |
| `plan-review` | The brief is closed | `docs/plan-<capability>.md`, reviewed from three angles by someone other than its author |
| `close-part` | The code of one part is written | Tests, a live run, a mutation run and a report that names what was not checked |
| `rule-change` | You want to add, change or delete a rule | The edit, and a clean linter run |
| `revision` | Once a quarter | A five-item pass over the rules and an entry in `docs/findings.md` |
| `field-report` | An incident on your live project concerned a rule | A checked text about it and a link that opens it as an issue here |

A skill only sets the order of work. The rule it follows is written once, in
the rules, and where the two differ, the rules are right.

`/cold-review full` is a command. It starts a separate Claude Code process
in an empty directory, hands it the rules and asks what cannot be understood
or acted on from the text alone. The result is a number: how many times that
reader would have had to ask you.

## Check the rules

```sh
python3 scripts/lint-rules.py           # exits 1 on any error
python3 scripts/lint-rules.py --stats   # the counts quoted on this page
bash scripts/test-lint-rules.sh         # proves the linter still catches defects
```

The third command runs only in a clone of this repository, not in your
project. It has been run on Linux only.

The linter fails on a missing section, a reference to an appendix item that
doesn't exist, a rule name in the main file or in a list with no rule behind it
in `docs/`, a rule that its list doesn't name, a list without paths, a
`docs/` file missing from the document table, a line wider than 84 characters,
Cyrillic text (other languages are not detected), a missing author line, an
origin tag split across two lines, a `[verified]` tag while `docs/findings.md`
holds no dated incident, and, in this repository, a version here that differs
from the changelog. It warns when the main file grows past 200 lines, when
a rule has no origin tag and, in a project with a `docs/structure.md`, when the
paths of a list match no file.

The test plants those defects in a copy and fails if the linter lets one
through. Neither script can tell whether a rule's check is real or its limit
is honest. That is what review is for.

In your project, the documents you write yourself, such as briefs, plans and
findings, are only checked for Cyrillic text and for a place in the
document table.

## What we know about the result

No project has been built on these rules yet, so no rule is `[verified]`.
The counts on 29 December 2026, from `lint-rules.py --stats`:

| What was counted | Number |
|---|---|
| Rule paragraphs that carry an origin tag | 168 |
| of them `[inherited]` from two earlier projects | 54 |
| of them `[taken on faith]` | 114 |
| Explicit "checked by" markers | 68 |

Of the seven skills, only `start-project` has been run: three times, on an
empty project with Claude Code 2.1.358, and not in full. Its step "before
the first line" was skipped and its version check had no network. Every run
found defects in the skill; it has not been run since the third fix. The other
six have not been run.

Two more things follow from the table. Fewer than half of the rules name
their check in a marked line; the rest name it inside the text or rest on
review. And the checks for your code are named, not shipped: you wire in the
tools from your columns of [the table](docs/stacks.md) once you have a stack.

Five reviews are on record. The first was a simulation by an assistant that
had helped write the rules. Three were run by an AI model in a separate
process and produced 48, 41 and 48 findings. The fifth was done by a model of
another vendor that had never seen the project: 154 findings. Every one was
answered by an edit, rejected or deferred with a reason, or recorded in the
table of rules that are knowingly not met. Many of the answers were read again
by separate runs, which found real defects in them; the last round after
reviews 3, 4 and 5 was not. The rules added since, on versions, commits and
the progress log, were read by one separate run each: five and six findings,
all fixed, and nobody has read the
fixes. The rule on field reports and its script have been checked only by the
assistant that wrote them. [The review
log](docs/cold-review-log.md) covers the five reviews and says how cold each
reading was.

## Who it won't suit

- **A script or a prototype you will throw away.** The "Before the
  first line" checklist alone takes about half a day.
- **A team that wants few rules.** The main file is short, but the full set in
  `docs/` is about 2,700 lines, and before a change the rules it touches have to
  be read there.
- **A project whose working language isn't English.** The rules require
  code, commits and working documents in English.
- **A stack outside PHP, TypeScript, Python and Rust** still works, but you
  add your own column to the table of tools.

## Questions before you adopt it

**Won't so many rules fill the context?**
Not all at once. [The Claude Code
documentation](https://code.claude.com/docs/en/memory) says to aim for under
200 lines per `CLAUDE.md`, because a longer one takes up more context and is
followed less well. The main file here has 116. We checked in Claude Code that
a list loads only when a matching file is opened. We haven't measured whether
the rules are followed better than in the single file of over a thousand lines
that came before version 0.6.0.

**What if my folders are named differently?**
Change the paths at the top of the files in `.claude/rules/`. They assume
`src/<Module>/Domain`, `Application`, `Infrastructure` and `Presentation`. A
list whose path matches nothing never loads.

**Can I take only a few rules?**
Yes. Copy each one with its check and its limit, and credit the author. Leave
the linter out: it expects the full set of sections.

**What if my project already has a `CLAUDE.md`?**
`adopt.sh` stops before copying anything. Run it on an empty folder and carry
over by hand what you want.

**Does it work with other AI assistants?**
The rules are plain Markdown, so another assistant can read them. The skills
and the cold review are made for Claude Code. We haven't tried the rules with
anything else in real work.

## Start with one step

Run `scripts/adopt.sh` on an empty folder and read the "Before the first
line" list in the `docs/checklists.md` it creates. Six items tell you whether
the rest is worth your half day. Nothing in your existing projects changes.

## Layout

```
CLAUDE.starter.md            the main file; becomes CLAUDE.md in your project
CLAUDE.md                    instructions for editing this repository
CONTRIBUTING.md              how a rule is added, changed or deleted
CHANGELOG.md
docs/                        the full text of the rules
  rules.md                   how a rule is written, tagged, found and deleted
  checklists.md              what must be ready before each stage
  language.md
  architecture-rules.md
  one-capability.md
  events.md                  events and jobs, the port contract suite
  model.md
  transactions.md
  database.md
  observability.md
  presentation.md
  oop.md
  ready-made.md
  tests.md
  configuration.md
  security.md
  users.md
  api-contract.md
  workflow.md
  documentation.md
  debt.md                    two rules and the debt register
  measurements.md            how to run an experiment on the environment
  origins.md                 the incidents the inherited rules come from
  non-compliance.md          the rules that are knowingly not met
  stacks.md                  which tool performs each check, per stack
  practices.md               the executor's working practices, tool traps
  verification-without-ritual.md   a one-page digest of the verification rules
  cold-review.md             the procedure
  cold-review-handoff.md     the text handed to the cold reader
  cold-review-log.md         what the reviews found
scripts/
  lint-rules.py              the document linter; --stats prints the counts
  test-lint-rules.sh         plants defects to prove the linter catches them
  adopt.sh                   copies the rules into a project
  cold-review.sh             headless cold review runner
  field-report.py            checks a report about a rule before it leaves
.claude/
  rules/                     lists of rule names, loaded by the opened file
  skills/                    the seven skills
  commands/cold-review.md
.github/
  workflows/lint-rules.yml
  ISSUE_TEMPLATE/field-report.md
.githooks/pre-push           the same two checks before a push
```

Your project writes its own `docs/structure.md`, `docs/capabilities.md`,
`docs/findings.md`, `docs/prior-art.md`, decision records, briefs, plans and
field reports.
They are not here: they describe your code, not the rules.

## License

© 2026 [Yura Yurev](https://yurev.uk/) · [Codelot](https://codelot.uk/)

You may use, change and share this work, for business too, if you credit the
author.

- **Everything outside `scripts/`,** the rules and skills included, is under
  [CC BY 4.0](LICENSE). Name the author, link to the source and the license,
  and say what you changed. The author line at the top of each document
  already does the first part, so keep it.
- **The `scripts/` folder** is under the [MIT license](scripts/LICENSE). Keep
  its copyright notice in copies.

You don't need to credit the author in the code you write by these rules.
