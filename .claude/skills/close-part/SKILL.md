---
name: close-part
description: Close one part of a plan before moving to the next - outer test, unit tests, mutation run on the changed files, a live run through the capability's own channel, and a report that names the residual risk. Use when a part's code is written and before starting the next part or opening a merge request.
---

# Close a part

The rules are `docs/tests.md` and `docs/workflow.md`; the rules
win where they differ. A part is closed when all of the following hold.

1. **Red was seen.** Each new test failed before the code existed, and the
   plan file keeps that failure for the part. If a test was never red, say
   so — it may be repeating existing behaviour.
2. **Green.** The part's closing criterion from the plan holds and the unit
   tests pass; the capability's outer test turns green with the last part.
3. **Live run.** Drive the capability through its own channel: a real request, a
   real action, the state inspected afterwards. For several surfaces, walk the
   plan's "surface × application state" table. If the channel does not exist
   yet, use the part's real entry point and say in the report that the channel
   was not exercised.
4. **Mutations ran** on the files this part changed — once, now, not after
   every edit. Survivors are killed or recorded in the plan with a reason.
   Read "did not apply" and the mutant count as carefully as the score: a
   mutant that vanished from the list is worse than a survivor.
5. **The same shape elsewhere.** For every fix made in this part, ask where
   else that shape occurs and check there.
6. **Documents.** A changed contract is in the specification; a new
   capability is in `docs/capabilities.md`; a new event is in the registry;
   what a user will notice has a line in `CHANGELOG.md` under "Unreleased"
   (from the first deploy).
7. **Progress.** The working tree is clean and pushed; "Progress" in the plan
   says the part is closed, names the last commit of its code and the next
   step, and keeps what was tried and dropped. This is a commit of its own,
   documents only.
8. **Incidents.** If this part fixed or met an incident on a live project, its
   three lines are in `docs/findings.md`, and the `field-report` skill has
   drafted a report or the entry says why there is none.

Match the effort to what changed: an edit with no executable code needs no
test run.

## Report

Name which files of rules were read for this part, and what was checked, not
what was inferred: "verified X, did not verify Y, Y is covered by Z". A gate
that was not run is not claimed. If the live run was impossible here, the part
is not closed — say what is missing.
