---
name: start-project
description: Set up a new project on these rules - choose and record the stack, collapse the stack table, delete what does not apply, and work through "step zero" and "before the first line". Use when the rules were just copied into an empty or new repository.
---

# Start a project on the rules

The rules are the root file (`CLAUDE.md`, or `CLAUDE.starter.md` before it
is renamed) and `docs/`. This skill is the order of work; where it and the
root differ, the root wins.

0. **Commit the rules as they were copied**, before any change: a deleted
   rule is restored from that commit.
1. **Stack.** Ask for language, framework, DBMS and environment if they are not
   decided. Check current versions at the source today, not from memory (root,
   "DRY, YAGNI and ready-made solutions"). Record stack, versions and the date
   of the check in `docs/adr/0001-stack.md`. Create `docs/findings.md` with the
   keeper's name (ask; by default whoever is adopting the rules) and the first
   dates of the calendar (root, "documentation"), then the headings "Incidents",
   "Deletions", "Revisions", "Experiments". If the source cannot be reached,
   write the version as open in the ADR and say so in the report; do not fill it
   from memory.
2. **Collapse the stack table.** In `docs/stacks.md`, keep the column of every
   language the project uses and delete the others; if one has no column, add it
   (root, "How to read this for your stack"), and bring the root's list of
   stacks and the notes under the table in line. If the root is still named
   `CLAUDE.starter.md`, rename it to `CLAUDE.md` (`scripts/adopt.sh` in the
   starter does this).
3. **Delete what does not apply**, with the user's confirmation for each
   (these deletions follow this step, not the `rule-change` skill):
   rules marked *Applies if …*; the messenger-bot subsection of
   `docs/users.md`; and, when there is no browser client, the three browser
   rules of the "Web application" set in `docs/security.md` — output
   escaping, browser sessions, request forgery. The rest of that set stays
   for any API ("Where the rules end" in that file). Deleting is the
   default; a rule that carries its own trigger condition may be left
   dormant instead, and the report says which was chosen.
   Before deleting, read the rule for a sentence that still applies (the
   response content type inside "output escaping" does, for any API) and
   keep that sentence. Then search for the rule's name and remove what
   pointed at it: the root's pointer lists, rows in `docs/stacks.md`,
   checklist and calendar items, mentions in other rules and in the
   skills. A question of the brief stays even when its rule goes: it is
   how the need is noticed again. The linter catches a leftover name in a
   pointer list and nothing else from this list. A kept sentence moves to
   the nearest rule
   that stays. Record each deletion as one
   line in `docs/findings.md`, with the condition that brings it back.
4. **Before the first line** — the six checklist items in the root:
   modules with inward dependencies and a check that fails before merge,
   one Composition Root, clone + one command, configuration validated at
   startup, linters and types in CI, the first test written red and seen
   red.
5. **Run `python3 scripts/lint-rules.py`** and fix what it reports. Update
   the counts the root quotes about itself from `--stats`. Add the linter
   to the project's CI as soon as the CI provider is known; the root
   requires it no later than "before the first user". If the provider is
   not known, ask instead of guessing.
6. **Report**: what was chosen, what was deleted, which checklist items are
   done and which are open, and which rows of `docs/debt.md` have come due
   now that the stack is chosen. Tick a box in the root only for an item
   whose check was run; do not claim the others. Commit the result as one
   commit and push it when there is a remote.

Stop before the first capability: that starts with the `brief` skill.
