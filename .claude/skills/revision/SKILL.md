---
name: revision
description: Run the calendar revision of the rules - the five-item pass over tags, the non-compliance table, uncheckable rules, dead rules, and weight. Use once a quarter or after a deploy, or when asked to audit the state of the rules.
---

# Calendar revision

The rule is in `docs/documentation.md`: the revision runs at least once a
quarter, has one named keeper and goes by a list, not by rereading. It takes
about an hour and is not a review of the whole file.

Start with `python3 scripts/lint-rules.py` and note the root's line count.

1. **Tags.** What became `[verified]` since the last revision
   (`docs/findings.md`)? What has stayed `[taken on faith]` for three
   revisions in a row — give it a check, or propose deleting it if nobody
   can name the damage any more. Name in the entry the rules you examined
   here: the next revision counts from the entries.
2. **Non-compliance table and `docs/debt.md`.** Has any trigger condition
   fired? Are there known violations that are not recorded there — direct
   pushes to the main branch that carried product code among them? Remove
   the dependency scan's exceptions that are past their date. A row
   without a price and a trigger condition is invalid and is removed.
3. **Uncheckable rules against today's tools.** The stack is chosen and
   linters exist: which rules can now get a check? List them.
4. **Dead rules.** Whose damage is no longer possible — the stack left, the
   subsystem is gone? Delete them, with one line in `docs/findings.md`. The
   text goes from `docs/`, the name from `.claude/rules/`, the line from the
   root if there is one.
5. **Weight and drift.** The root's size against the threshold of 200 lines;
   do the paths in `.claude/rules/` still match the code; the number
   of questions in the last cold review against the one before. Run
   `python3 scripts/field-report.py --pending`; for each incident it names,
   use the `field-report` skill.

Then the calendar the keeper runs: restore-from-backup check, contract run
against third-party APIs, dependency updates, cold review. A missed date is
a finding.

## Output

Edits made through the `rule-change` skill, and one entry in
`docs/findings.md`: the date, who ran it, the result per item. Give numbers
— lines, counts of tags, share of rules with a check — not impressions.

If three revisions in a row found nothing, plant a known defect in the next
one to learn whether the pass still sees.

Propose deletions and changes; the keeper decides. Do not run a cold review
inside this conversation — it carries the project's history.
