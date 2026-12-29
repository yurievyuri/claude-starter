# Claude Starter

Imagine you tell an AI executor to "keep the domain independent of
infrastructure". It agrees, and an hour later it imports the database client
straight into a use case, because that was faster. The rule said what to
value. It didn't say what breaks, or what stops it.

This starter is a `CLAUDE.md` for Claude Code in which every rule names the
damage it prevents, the check that catches it and the point where it stops
applying. It comes with the documents the rules point to, six skills that
run their procedures, and a linter that keeps the rules themselves intact.
It doesn't write your code linters, and nobody has measured yet whether
projects built on it go better.

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

**Current version:** 0.4.1, 29 December 2026. See [what changed](CHANGELOG.md)
and [how to change a rule](CONTRIBUTING.md).

## What changes in a rule

| Topic | A rule named by principle | The same rule here |
|---|---|---|
| Interfaces | Follow the interface segregation principle. | **A port per capability, not per component.** The sign of a violation: an implementation writes a stub for a method nobody will call on it. |
| Module boundaries | Keep the domain independent of infrastructure. | **A module boundary is held by a check, not by an agreement.** Dependencies point inward only, and a violation fails the work before merge: the compiler, or an architecture linter in CI. |
| Tests | Write tests first. | **Red before green, and the red must be seen.** A test that never failed may have copied the mistake of existing behaviour. |

The right-hand column quotes [the rules](CLAUDE.starter.md). Each one also
carries an origin tag, so you know how expensive it is to argue with:

| Tag | Where the rule comes from |
|---|---|
| `[verified]` | An incident in your own project, with an entry in `docs/findings.md` |
| `[inherited]` | A mistake paid for on an earlier project; the incidents are listed in the appendix |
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

   It copies the rules as `CLAUDE.md`, the `docs/` folder, two scripts, the
   skills and the two licence notices, and writes the version of the rules
   at the top of `CLAUDE.md`. It overwrites nothing: if one of those
   files already exists, it stops before copying anything.

2. Open your project in Claude Code and call the `start-project` skill. It
   asks for your stack, records it, keeps your columns in
   [the table of tools](docs/stacks.md) and walks through the first
   checklist: six items, about half a day.

3. Add the document linter to your CI:

   ```sh
   python3 scripts/lint-rules.py
   ```

Without Claude Code, do step 2 by hand: the root file has a "Step zero" and
a "Before the first line" checklist.

### Move to a newer version

Nothing updates by itself: your project has deleted rules it doesn't need and
changed others, and a script would undo that. The version you have is at the
top of your `CLAUDE.md`, with the commit it came from in brackets. In your
clone of this repository, put that commit in place of `e5a6a57`:

```sh
git fetch
git diff e5a6a57 origin/main -- CHANGELOG.md CLAUDE.starter.md docs scripts .claude
```

The diff starts with the new changelog entries. Carry over what you want,
change the version and the commit at the top of `CLAUDE.md` and run the
linter. You can give this to Claude Code: "move our rules to the newer version
by this diff, keep our deletions and edits".

## What you get

| Part | What it is |
|---|---|
| [`CLAUDE.starter.md`](CLAUDE.starter.md) | The rules: 19 sections from language to measurements, checklists for four stages, an appendix of 18 incidents the inherited rules come from, and a table of the rules that are knowingly not met |
| [`docs/`](docs/) | The longer sections, moved out of the root: database, observability, output, configuration, security, users, the external contract, workflow, ready-made solutions, tests, events and jobs |
| [`docs/stacks.md`](docs/stacks.md) | Which tool performs each named check in PHP, TypeScript, Python and Rust. An empty cell says that no stock tool was found |
| [`.claude/skills/`](.claude/skills/) | Six skills, listed below |
| [`scripts/lint-rules.py`](scripts/lint-rules.py) | The linter for the rules themselves |
| [`scripts/cold-review.sh`](scripts/cold-review.sh) | A review by a reader with no history of your discussions |

The rules cover architecture and module boundaries, data at the boundary,
transactions, tests, security for web applications, users and roles, and
the way work is planned and reviewed.

## Skills

Describe the task in your own words, or call a skill by name.

| Skill | When you need it | What you get |
|---|---|---|
| `start-project` | The rules were just copied into a project | A recorded stack and the first checklist done |
| `brief` | A new capability, before any code | `docs/brief-<capability>.md` from three rounds of questions |
| `plan-review` | The brief is closed | `docs/plan-<capability>.md`, reviewed from three angles by someone other than its author |
| `close-part` | The code of one part is written | Tests, a live run, a mutation run and a report that names what was not checked |
| `rule-change` | You want to add, change or delete a rule | The edit, and a clean linter run |
| `revision` | Once a quarter | A five-item pass over the rules and an entry in `docs/findings.md` |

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

The linter fails on a missing section, a reference to an appendix item that
doesn't exist, a rule name in the root with no rule behind it in `docs/`, a
`docs/` file missing from the document table, a line wider than 84
characters, non-English text, a missing author line, an origin tag split
across two lines, and a `[verified]` tag while `docs/findings.md` holds no
dated incident. It warns when the root grows past 1200 lines and when a rule has no
origin tag.

The test plants each of those defects in a copy and fails if the linter lets
one through. Neither script can tell whether a rule's check is real or its
limit is honest. That is what review is for.

In your project, the documents you write yourself, such as briefs, plans and
findings, are only checked for language and for a place in the document
table.

## What we know about the result

No project has been built on these rules yet, so no rule is `[verified]`.
The counts on 29 December 2026, from `lint-rules.py --stats`:

| What was counted | Number |
|---|---|
| Rule paragraphs that carry an origin tag | 162 |
| of them `[inherited]` from two earlier projects | 54 |
| of them `[taken on faith]` | 108 |
| Explicit "checked by" markers | 62 |

Of the six skills, only `start-project` has been run: three times, on an
empty project with Claude Code 2.1.358, and not in full. Its step "before
the first line" was skipped and its version check had no network. Every run
found defects in the skill; it has not been run since the third fix. The
other five have not been run.

Two more things follow from the table. Fewer than half of the rules name
their check in a marked line; the rest name it inside the text or rest on
review. And the checks for your code are named, not shipped: you wire in the
tools from your columns of [the table](docs/stacks.md) once you have a stack.

Five reviews are on record. The first was a simulation by an assistant that
had helped write the rules. Three were run by an AI model in a separate
process and produced 48, 41 and 48 findings. The fifth was done by a model of
another vendor that had never seen the project: 154 findings. Every one was
answered by an edit, rejected or deferred with a reason, or recorded in the
table of rules that are knowingly not met. The answers were read again by
separate runs, which found real defects in them; the last few answers have
not been read by anyone. [The review log](docs/cold-review-log.md) has all of
it, and says how cold each reading was.

## Who it won't suit

- **A script or a prototype you will throw away.** The first checklist alone
  takes about half a day.
- **A team that wants a short rule file.** The root alone is over a thousand
  lines, and most rule texts sit in `docs/` on top of that.
- **A project whose working language isn't English.** The rules require
  code, commits and working documents in English.
- **A stack outside PHP, TypeScript, Python and Rust** still works, but you
  add your own column to the table of tools.

## Start with one step

Run `scripts/adopt.sh` on an empty folder and read the "Before the first
line" checklist in the `CLAUDE.md` it creates. Six items tell you whether
the rest is worth your half day. Nothing in your existing projects changes.

## Layout

```
CLAUDE.starter.md            the rules; becomes CLAUDE.md in your project
CLAUDE.md                    instructions for editing this repository
CONTRIBUTING.md              how a rule is added, changed or deleted
CHANGELOG.md
docs/
  database.md                sections moved out of the root; the root keeps
  observability.md           the rule names and a link
  presentation.md
  configuration.md
  security.md
  users.md
  api-contract.md
  workflow.md
  ready-made.md
  tests.md
  events.md                  events and jobs, the port contract suite
  stacks.md                  which tool performs each check, per stack
  measurements.md            how to run an experiment on the environment
  practices.md               the executor's working practices, tool traps
  verification-without-ritual.md   a one-page digest of the verification rules
  debt.md                    the debt register
  cold-review.md             the procedure
  cold-review-handoff.md     the text handed to the cold reader
  cold-review-log.md         what the reviews found
scripts/
  lint-rules.py              the document linter; --stats prints the counts
  test-lint-rules.sh         plants defects to prove the linter catches them
  adopt.sh                   copies the rules into a project
  cold-review.sh             headless cold review runner
.claude/
  skills/                    the six skills
  commands/cold-review.md
.github/workflows/lint-rules.yml
.githooks/pre-push           the same two checks before a push
```

Your project writes its own `docs/structure.md`, `docs/capabilities.md`,
`docs/findings.md`, `docs/prior-art.md`, decision records, briefs and plans.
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
