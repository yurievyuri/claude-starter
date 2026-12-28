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
1. **Stack.** Ask for language, framework, DBMS and environment if they
   are not decided. Check current versions at the source today, not from
   memory (root, "DRY, YAGNI and ready-made solutions"). Record stack,
   versions and the date of the check in `docs/adr/0001-stack.md`. If the
   source cannot be reached, write the version as open in the ADR and say
   so in the report; do not fill it from memory.
2. **Collapse the stack table.** In `docs/stacks.md`, keep the column for
   this stack and delete the others; if the stack has no column, add one
   (root, "How to read this for your stack"). If the root is still named
   `CLAUDE.starter.md`, rename it to `CLAUDE.md` (`scripts/adopt.sh` in the
   starter does this).
3. **Delete what does not apply**, with the user's confirmation for each:
   rules marked *Applies if …*; the messenger-bot subsection of
   `docs/users.md`; and, when there is no browser client, the three browser
   rules of the "Web application" set in `docs/security.md` — output
   escaping, browser sessions, request forgery. The rest of that set stays
   for any API ("Where the rules end" in that file). A rule that carries
   its own trigger condition may stay dormant instead; say which you chose.
   Before deleting, read the rule for a sentence that still applies (the
   response content type inside "output escaping" does, for any API) and
   keep that sentence. Then search for the rule's name and remove what
   pointed at it: the root's pointer lists, rows in `docs/stacks.md`,
   checklist and calendar items, mentions in other rules and in the
   skills — the linter does not catch these. Record each deletion as one
   line in `docs/findings.md`, with the condition that brings it back.
4. **Before the first line** — the six checklist items in the root:
   modules with inward dependencies and a check that fails before merge,
   one Composition Root, clone + one command, configuration validated at
   startup, linters and types in CI, the first test written red and seen
   red.
5. **Run `python3 scripts/lint-rules.py`** and fix what it reports. Update
   the counts the root quotes about itself from `--stats`. Add the linter
   to the project's CI; if the repository has no remote yet, ask which CI
   the project uses instead of guessing.
6. **Report**: what was chosen, what was deleted, which checklist items are
   done and which are open. Tick a box in the root only for an item whose
   check was run; do not claim the others.

Stop before the first capability: that starts with the `brief` skill.
