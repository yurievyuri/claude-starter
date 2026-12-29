# Contributing

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

To suggest a change, open a pull request with one change and say which
damage it prevents — with the incident, if there was one. Add a line to
`CHANGELOG.md`. The owner decides what goes into `main`. Your change is
published under the licenses named in `README.md`.

This repository is a system of engineering rules: the root file
`CLAUDE.starter.md` and `docs/`. The rules describe how people and model
executors work in projects. This file is how the rules themselves are
edited; it is also the instruction given to an assistant that helps edit
them.

## Canon and files

The canon is this repository. Any mirror (a project knowledge base, a
chat context) lags until it is re-uploaded by hand; where they differ, the
repository is right.

Composition, by how often a text is needed: the root (what every session
needs and the map), `.claude/rules/` (the names of the rules, loaded by the
path of the opened file) and `docs/` (the full text of sections 0–18, the
checklists, the appendix `origins`, `non-compliance`, `stacks`, `practices`,
`cold-review*`). How the three fit together is in `docs/rules.md`. A rule is
changed in `docs/`; its name in the list and in the root follows.

**Before an edit, the file is reread**: a version held from the middle of a
conversation goes stale after every replacement, and an edit from memory
overwrites the wrong line.

## Language

English, everywhere: the rules, `docs/`, `findings.md`, `debt.md`,
`cold-review*`, and the working artifacts (code, commits, ADRs,
`structure.md`, `capabilities.md`, `architecture.md`, `prior-art.md`,
`runbook.md`, `brief-*`, `plan-*`, the specification). No second-language
edition is maintained.

The author line appears once, in the header of every document:
`*Author — yurev.uk, codelot.uk · Telegram @yurievyuri.*`

## What a rule must be

1. **named by damage**, not by principle: what exactly breaks;
2. **a named check** — a linter, a test, a hook, a build. A rule that rests
   on memory does not hold;
3. **an origin tag**: `[verified]` (an incident here, an entry in
   `findings.md`), `[inherited]` (someone else's paid-for lesson),
   `[taken on faith]`. A rule without a tag is a defect of the document;
4. **a limit** — where the rule stops applying. Without a limit a rule
   degenerates into a rite;
5. **a trigger condition** for anything that is not needed at once.

A tag is promoted only by an incident. A rule whose damage is no longer
possible is deleted, with a record. A refuted rule is rewritten, not
removed.

## The trade: before the rule's text, not after

Before writing the wording — one line with four answers:
**damage · check · limit · what leaves in exchange**. The place is named in the same
line: the text goes to `docs/`, the name to its list in `.claude/rules/`; the
root gets a line only for what every session needs.

Declining the trade is allowed, but it is said out loud with the reason and
goes into the count: "the root grew by N lines, there was no trade". A ban
nobody mentions is bypassed unnoticed; a named one is visible.

## Session limit

Edits in one conversation pile up, and the file stops being held in one
reading: the last big additions produced two contradictions each. So **every
three or four edits** — an integrity check and the root's size said out loud
against the threshold of 200 lines. If the threshold is crossed, the next
request starts with a deletion pass over dead rules, not with a new edit.

## Editing and checking

An edit is a pointwise replacement of lines, not a rewrite of the file.
References go by section name ("database", "tests"), not by number. Line
width up to 84 characters, except tables, checklists and the header.

Integrity check after an edit: `python3 scripts/lint-rules.py` — appendix
items are all used and all exist, every file in `docs/` is in the document
table, sections 0–18 are in place, the names in the root and `.claude/rules/`
match the rules in `docs/` both ways, no long lines, no triple blank lines. CI
runs the same script and `scripts/test-lint-rules.sh`, which plants defects to
prove the linter still catches them; a new linter check gets a planted defect
there. What the linter does not check — whether a rule's check and limit are
real — is the review's job. Numbers quoted about the document come from
`python3 scripts/lint-rules.py --stats`, not from counting by hand.

Run `git config core.hooksPath .githooks` once per clone: the pre-push hook
runs the linter and its test, so a red tree does not leave the machine. A
check whose exit code is hidden behind a pipe is not a check — one commit
went out red that way.

## Review

Reviews differ by **angle**, not by count: mechanics (links, numbering,
paths), executability (can one act on this from scratch), economics (what
costs more than it buys), the adversary (where the document lies about
itself), coherence (have neighbouring rules drifted apart). A repeated pass
with the same eye does not count as a review and yields no findings.

After every proposal — a check of one's own text against the document's
rules. Name what is found plainly, including defects in one's own earlier
edits.

## What not to do

- do not run a cold review in a conversation that carries the project's
  history: it is warm by definition. The procedure and the handoff text are
  `docs/cold-review.md` and `docs/cold-review-handoff.md`; in such a
  conversation one can only simulate, and must say so;
- do not extend the brief's mandatory questions without need — the three
  rounds are already full;
- do not pass a plan off as a result and do not claim checks that were not
  run.

## How to answer

Briefly and to the point. First what was done or found, then why. State
disagreement with a request directly and with a reason: a wrong rule
wording costs more than an argument about it. Judgements about the document
are given in numbers (lines, share of rules with checks), not impressions.

At the end of an edit — a reminder that the canon is updated by hand:
the repository and any mirror.
