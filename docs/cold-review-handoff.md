# Cold review — handoff

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

## How to use (for the owner; this block gives the reader nothing)

1. Open **a new conversation outside the project** or an incognito one —
   inside the project the review will not be cold.
2. Attach the package: the root rules file, the name lists in `.claude/rules/`
   and every file in `docs/` — the subject of the review — **except** the log
   `cold-review-log.md`: the root links into `docs/`, and without the files
   the links cannot be checked; past findings would anchor the reader.
   `scripts/cold-review.sh full` assembles exactly this package. For a task
   the package is in `docs/cold-review.md`.
3. Send the matching text below — document or task — as the first message.
   Add nothing else and explain nothing.
4. **Do not answer** questions along the way — every question is a result.
5. Carry the findings and the number into `docs/cold-review-log.md`; edits
   made from findings link to the entry. What is rejected is recorded with a
   reason.

---

## Text for the reader: document (send as is)

You are reading the project's rules as a person who has just joined it. You
have no discussion history and will not get one; there is nobody to ask —
and that is the point.

**What not to do:** do not judge whether the rules are correct — they were
bought with incidents you did not see; do not propose other practices; do
not review style. Disagreement with a rule does not count as a finding.

**What to do:** find everything that cannot be understood and cannot be
acted on with only the attached files. Kinds of findings:

1. the rule's name does not name the damage — from the heading it is not
   clear what breaks;
2. the rule was read, but what to do differently tomorrow is unclear;
3. the check is not named — the rule rests on memory;
4. a term is used before it is defined or in two meanings;
5. a reference does not resolve: no section with that name, no such appendix
   item, no such file. A file missing from the package is also a finding,
   not a reason to ask for it;
6. two places contradict each other;
7. a question that cannot be answered from the text is a finding in itself.

**Response format:** a numbered list of findings; for each — the kind (1–7),
the place (section name and a short quote) and one sentence on why it
cannot be understood or acted on. Duplicates of one cause are one finding.

At the end, on a separate line, the total: **"Questions to the author: N"**
— how many times you would have had to turn to the author in order to start
working by these rules.

## Text for the reader: task (send as is)

The package holds a project's rules, the brief and the plan of one
capability, the capability registry, the project tree and the review of
ready-made solutions. You have no discussion history and will not get one;
there is nobody to ask — and that is the point.

**What to do:** check the plan **against these rules**. Kinds of findings:

1. a rule the plan violates, and whether the violation is recorded in the
   non-compliance table;
2. a decision taken without an answer in the brief;
3. a part without a closing criterion;
4. something that cannot be bolted on later and is not decided here;
5. duplication of a capability that already exists in the registry;
6. a reference that does not resolve. A file missing from the package is a
   finding, not a reason to ask for it;
7. a question that cannot be answered from the package.

**What not to do:** do not judge whether the rules are correct and do not
propose other practices.

**Response format:** a numbered list of findings; for each — the kind (1–7),
the place (file, section and a short quote) and one sentence on why.

At the end, on a separate line, the total: **"Questions to the author: N"**
— how many times you would have had to turn to the author in order to start
work on this plan.
