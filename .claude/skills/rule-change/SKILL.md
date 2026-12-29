---
name: rule-change
description: Add, change or delete a rule in docs/, its name in .claude/rules/ and, if every session needs it, its line in the root. Use for any edit to the rules themselves - a new rule, a rewording,  promoting a tag after an incident, a deletion pass.
---

# Change a rule

The steps below are enough on their own; the starter repository's
`CONTRIBUTING.md` holds the full conventions. In order:

1. **Reread the file** you are about to edit. A version held from earlier
   in the conversation is stale.
2. **Size first.** Run `python3 scripts/lint-rules.py` and read the root's
   line count. If the root is over its threshold of 200 lines,
   the next edit is a deletion pass over rules whose damage is no longer
   possible — not a new rule. Say so before doing anything else.
3. **The trade, before any wording** — one line with four answers:
   damage · check · limit · what leaves in exchange. Name the place: the
   body goes to `docs/`, its name to the list in `.claude/rules/`. A line in
   the root is only for what every session needs and what keeps being broken:
   it loads every time, so something leaves the root in exchange.
4. **Write the rule**: named by the damage, a named check (linter, test,
   hook, build), an origin tag, a limit, a trigger condition for anything
   not needed on day one. New rules are `[taken on faith]` unless an
   incident is cited: `[inherited]` needs an appendix item, `[verified]`
   needs an entry in `docs/findings.md`.
5. **Edit pointwise** — replace lines, do not rewrite the file. References
   go by section name, not number. Lines up to 84 characters.
6. **Run the linter again**; fix every error and read every warning.
7. **Check your own text against the rules** and name what you find,
   including defects in earlier edits.
8. **Report**: what changed, the root's size against the threshold, what
   the linter does not cover for this change.

Disagree out loud when a requested rule has no nameable damage or no
possible check: a wrong rule costs more than the argument about it.

A tag is promoted only by an incident. A refuted rule is rewritten, not
removed. A rule whose damage is no longer possible is deleted, with one
line in `docs/findings.md`.
