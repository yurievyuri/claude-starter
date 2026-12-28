---
name: start-project
description: Set up a new project on these rules - choose and record the stack, collapse the stack table, delete what does not apply, and work through "step zero" and "before the first line". Use when the rules were just copied into an empty or new repository.
---

# Start a project on the rules

The rules are the root file (`CLAUDE.md`, or `CLAUDE.starter.md` before it
is renamed) and `docs/`. This skill is the order of work; where it and the
root differ, the root wins.

1. **Stack.** Ask for language, DBMS and environment if they are not
   decided. Check current versions at the source today, not from memory
   (root, "DRY, YAGNI and ready-made solutions"). Record stack, versions and
   the date of the check in `docs/adr/0001-stack.md`.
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
   for any API ("Where the rules end" in that file). Remove the matching
   names from the root's pointer lists, and record each deletion in
   `docs/findings.md`.
4. **Before the first line** — the six checklist items in the root:
   modules with inward dependencies and a check that fails before merge,
   one Composition Root, clone + one command, configuration validated at
   startup, linters and types in CI, the first test written red and seen
   red.
5. **Run `python3 scripts/lint-rules.py`** and fix what it reports. Add it
   to the project's CI next to the code linters.
6. **Report**: what was chosen, what was deleted, which checklist items are
   done and which are open. Do not claim an item whose check was not run.

Stop before the first capability: that starts with the `brief` skill.
