# Cold review of a document

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).
Questions about the rules and proposed edits go there too.*

The procedure for the rule "clarity is checked by a reader without history"
(root file, "documentation"). Here is how to run it; there is why and when.

## Two subjects of review

A cold review is run on a **document** (is it clear to a reader without
history) and on a **task** — a brief with a plan before code is written
("workflow", the second angle of the plan review). The coldness conditions
are shared; the package and the questions differ.

The difference in strength: for a document the reviewer cannot judge the
substance — they do not have our incidents. For a task they can: the rules
are in the package, and they check conformance to our criterion, not to
general practice.

## Coldness conditions

The reviewer gets **the artifacts and not the discussion**. Not passed on:
the correspondence history, the author's explanations, "we decided this
because" — the last one especially, it turns the review into a
confirmation. Nor are answers to questions along the way: a question is a
result, not an obstacle.

In practice that is a separate conversation outside the project, an
incognito mode or another person. A conversation inside the project will not
be cold — there is project memory there, and the review comes out warmer than
it seems, and the illusion of independence is worse than its absence.

One reader is cold **once**. It is a consumable resource: spend it on a
version you consider ready.

## Package

**For a document:** the root file and `docs/`, **except
`cold-review-log.md`** — past findings would anchor the reader, and the
number would stop being comparable between reviews.

**For a task:** the root rules file and `docs/`, except the log, as for a
document — the text of most rules is there, not in the root;
`docs/brief-<capability>.md` and `docs/plan-<capability>.md` — the subject
of the review; `docs/capabilities.md` and `docs/structure.md` — otherwise
it is not visible that the capability already exists and is sprawling;
`docs/prior-art.md` — otherwise the reviewer will propose what was already
looked at and rejected; the ADRs the plan cites. Nothing else. "`docs/`"
here is every `docs/*.md` except the log and the briefs and plans of other
capabilities, so `docs/architecture.md` is in it.

The ready text to hand to the reader is `docs/cold-review-handoff.md`: the
package, the role and the response format in one file, handed over together
with the package.

## Automated run

`/cold-review full|min [capability]` (a wrapper around
`scripts/cold-review.sh`; needs the Claude Code CLI installed). The script
starts a **fresh headless context** in an empty directory — coldness is a
property of the process boundary, and an empty directory keeps the
project's own instruction files out of it; the text for the reader comes
from the handoff file. For a reader the script cannot start — a person, a
model of another vendor — `COLD_REVIEW_PACKAGE=out.md scripts/cold-review.sh
full` writes the same text and package to one file and runs nothing; with
a path that ends in `/` it writes a folder instead — the reader text as
`README.md` and the files at their paths — to publish as a branch of its
own and hand over as a link. The answer is saved to
`docs/cold-review-runs/` by hand.

Two modes, and they measure different things:

- **full** — the whole package by this procedure: a review of the coherence
  of the artifact set;
- **min** — only the subject (for a document — the root; for a task — the
  brief and the plan): a self-sufficiency probe. Links to files absent from
  the package will fire as findings — that is expected and is the point of
  the mode.

Numbers are comparable only within one mode and one kind of reader: the log
records `mode` and `reviewer: model|human`. A model reader is cold to our
history but not empty — general practice lets it fill in meaning where a
human newcomer would stumble, so the model number is a lower bound on
unclarity. Raw run output goes to `docs/cold-review-runs/`; a curated entry
is carried into the log. The verdict on findings is not automated: a system
that marks its own check as passed is the "killed 53 of 53" report (root
file, appendix, item 7).

The package is assembled **before** the review and is not topped up along
the way. If something was missing from it, that is a finding, not a reason
to send a file: a plan that cannot be reviewed from the artifacts cannot be
handed to another executor either.

## What to ask

The words sent to the reader live in one place, `docs/cold-review-handoff.md`:
one text for a document, one for a task. They are not repeated here, so the
two cannot drift apart; the script reads them from that file.

## What counts as a finding

1. **The rule's name does not name the damage** — from the heading it is not
   clear what breaks.
2. **It is unclear what to do differently** — the rule was read, behaviour
   did not change.
3. **The check is not named** — the rule rests on memory.
4. **A term is used before it is defined** ("pass", "capability",
   Composition Root) or used in two meanings.
5. **A reference does not resolve** — no section with that name, no such
   appendix item, no such `docs/` file.
6. **Two sections contradict each other.** Here the cold reader is stronger
   than we are: memory of intent smooths the contradiction over, and they
   see it.
7. **A question that cannot be answered from the text.** Every such question
   is a defect of the document, not a gap in the reviewer.

For a task, add: a decision taken without an answer in the brief; a part
without a closing criterion; a rule violation not recorded in the
non-compliance table; what cannot be bolted on later ("DRY, YAGNI and
ready-made solutions"); duplication of a capability already in
`capabilities.md`.

Not counted: disagreement with a rule, a proposal of a different practice, a
remark on style. The correctness of the rules is reviewed by whoever has the
experience; the cold reviewer has none, and that is not a shortcoming but a
condition.

## What is recorded

In `docs/cold-review-log.md` — the date, the subject (document or
capability), the version (commit), **the number of questions to the author**
and the list of findings by the kinds above. The number is the main thing:
it is compared with the previous time. If it grows, the document is drifting
towards "clear to those who were there".

An edit made from a finding links to the entry. A finding rejected
deliberately is recorded too — with a reason, not silently: otherwise the
next review brings it back, and nobody remembers it was already discussed.
