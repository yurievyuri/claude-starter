# Verification without ritual

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

Distilled from incidents on two projects. In *your* project these are
testimony, not proof — trust them, verify them, and rewrite any rule your own
incidents disprove. Each rule is named after the damage it prevents; a rule
whose damage you cannot name is a rite, and rites get skipped on the worst day.
This page is a digest: where it and the rules (`docs/tests.md`,
`docs/workflow.md`) differ, the rules win.

**1. The kind of test is chosen by risk, not by rite.**
A test written for ritual is a green checkmark that removed no risk — and it
costs like a real one: run time on every change, edit time on every refactor.
For each test, name the risk it removes; a test with no answer is a candidate
for deletion, like any code without a caller.

**2. Verification is proportional to what the change carries.**
A change with no executable code — documentation, comments, config already
covered elsewhere — needs no test run. Running one is not caution; it is noise
that hides the signal of the runs that matter.

**3. Expensive suites gate completed work, not every step.**
Mutation testing, full e2e, long integration runs: once per logically complete
part, and at merge — not after every edit. *Paid for:* ~20 mutation runs in
one ticket where 3 would have given the same verdict; minutes became hours.

**4. Know what each gate actually buys.**
Mutation testing improves the quality of the *tests*, not the correctness of
the *product*. *Paid for:* in one ticket it found genuinely untested
arithmetic and forced out dead code — all in code that was already right — and
caught zero of the defects that shipped. Keep it; never mistake it for a
correctness oracle.

**5. Green gates do not replace driving the thing live.**
*Paid for:* every real defect of a two-day ticket was found by using it — a
screenshot, a real action, a state driven through the debug API — after five
review rounds and a 100% mutation score had passed. Closing a part includes a
live run through its own channel. Per-function tests are structurally silent
about a missing condition *between* surfaces: for anything with several
surfaces, write one table of surface × application state — which state may
show what. That single table catches the class unit tests cannot.

**6. A clean run is ambiguous: honest or blind — a planted defect tells.**
When a check (a suite, a review, a gate) comes back empty three times in a
row, plant a defect it is obliged to catch. Caught — the check is alive and
the quiet was honest: you may thin its cadence with a clear conscience.
Missed — the check went blind: fix the check, do not cancel it; its empty
runs meant nothing. Never thin without planting: saving and blindness look
identical from outside. *Paid for (the blind check; planting itself is still
taken on faith, see "workflow"):* an edit to a mutation list silently cut
31 mutations of 89 — the report said "53 of 53 killed". A check that
vanishes is worse than a check that fails: the failure is visible.

**7. The report names what was verified, not what was inferred.**
"Tests pass" and "it works" are different claims. A gate you did not run is
not claimed; a plan is not presented as an outcome. State the residual risk:
"verified X, did not verify Y, Y is covered by Z" beats a green checkmark.
