# Appendix. Where the rules came from

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

Incidents from previous projects: items 1–13 — a local gateway to macOS
system services; items 14–18 — a web project run with a model executor (full
write-ups in `docs/practices.md`). Here they are unverifiable — treat them as
**testimony, not proof**: that is exactly why such rules are tagged
`[inherited]` and not `[verified]`. When something similar happens here, the
entry moves to `docs/findings.md` and the rule's tag changes.

1. **The mechanism was written, but the use case walked past it.** The
   protection against concurrent changes was written, tested and wired — and
   the second use case did not use it and repeated the state corruption one
   to one. The rule: safe behaviour is the default ("architecture").
2. **A type caught what only review had pointed at.** After splitting the
   identifiers into different types, the code that fabricated a fake
   descriptor with an empty identifier stopped compiling ("model and data").
3. **Checks copied into three use cases.** A leak of other people's names was
   closed twice and twice remained: "fix it" meant fixing one copy of three.
   Hence the pass as the only way to a resource ("model and data").
4. **Failure in the middle of a two-step write.** "Delete yours, insert the
   received" was committed as two transactions; a failure between the steps
   left the consumer without data, and the error message said nothing about
   it ("transactions").
5. **The health check requested access and hung for ten seconds.** The
   "alive" route must be cheaper than what it checks ("observability").
6. **749 lines written ahead were deleted** — not because they were bad, but
   because the task belonged to the consumer, not the service ("DRY, YAGNI
   and ready-made solutions").
7. **An edit of the mutation list cut 31 of 89; the report said "killed 53
   of 53".** A vanished mutant is more dangerous than a survivor ("tests").
8. **Both leaks lived in errors**, and one was designed as help for a human:
   the message "here is what actually exists" revealed other people's names
   ("security").
9. **Sixteen concurrent operations by one owner produced thirty records
   instead of two.** It was closed by a per-owner queue, not by repeated
   checks ("users").
10. **Twice in a row the found instance was closed while the neighbouring one
    was left** — an existence oracle and a name leak ("workflow").
11. **The price of debt was copied from someone else's half.** "We'd have to
    set up a second store" justified an unsplit type for years; on checking,
    it was twenty minutes of work ("debt").
12. **"Memory corruption in the compiler" that never was:** the cause was
    stale incremental build state; the workaround lived in the code for half
    a day ("measurements").
13. **A review of other people's projects cancelled our own expensive plan.**
    Before writing our own, seven open analogues were studied: one had a way
    to solve the access task through its own bundle identifier — cheaper and
    more reliable than the planned self-signed certificate. The same review
    showed what nobody had — that became the positioning ("DRY, YAGNI and
    ready-made solutions").
14. **The probe read a superglobal not populated in that context** — the fix
    was considered broken for hours; the control cost one command, and the
    conclusion was voiced before the control ("measurements", "workflow").
15. **A hand-written copy of the state machine gave a confidently wrong
    answer twice in an hour** — the raw rows refuted both ("measurements").
16. **About twenty mutation runs in one ticket,** where three would have
    sufficed for the same verdict ("tests", "workflow").
17. **All the production defects of a two-day ticket were found by a live
    run** — after five rounds of review and one hundred percent mutation;
    per-function tests were silent about a missed condition between surfaces
    ("tests").
18. **The probe "passed" because its filter matched nothing due to escaped
    quotes;** a config tied to line numbers silently shifted on an insert
    above — the tool traps are collected in `docs/practices.md`.
