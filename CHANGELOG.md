# Changelog

The version is in `README.md`. A change to what a rule requires raises the
second number; fixes that leave the requirements as they were raise the
third.

## 0.1.2 · 28 December 2026

- Linter: a ticked checklist item no longer fails on width; ADRs in
  `docs/adr/` are checked for language. Both have a planted case in
  `test-lint-rules.sh`.
- `docs/security.md`: an API without a browser keeps the upload rule too.
- `start-project` skill, after a third run: what else goes stale when the
  stack table is collapsed, where a kept sentence goes, when to add the
  linter to CI, which debt rows come due, one commit at the end.

## 0.1.1 · 28 December 2026

- Eight open review findings closed by wording the text already implied:
  glosses for "fitness", "resource descriptor" and "operation"; where a
  developer's local database fits; the external call as a step before the
  transaction; transition events without subscribers; "staging" as an
  environment only; the planted defect for a suite and a gate. 15 findings
  remain open.
- `start-project` skill, after a second run: commit the rules before
  changing them; what to do when a version cannot be checked; remove every
  reference to a deleted rule, not only its name in the pointer lists; keep
  a sentence of a deleted rule that still applies.
- README: the clone address.

## 0.1.0 · 28 December 2026

The first edition in English. It has not been used on a project yet.

- Rules: the root file with sections 0–18, four checklists, an appendix of
  18 incidents and the table of rules that are knowingly not met. Ten
  sections live in `docs/`: database, observability, output, configuration,
  security, users, the external contract, workflow, ready-made solutions,
  events and jobs.
- New in this edition: events and background jobs with a contract suite for
  the queue port; nine rules for web applications, mapped to the OWASP Top
  10 of 2021; named checks for the object-oriented rules.
- `docs/stacks.md`: which tool performs each named check in PHP, TypeScript,
  Python and Rust, and which names were checked at the source.
- Six skills for Claude Code: `start-project`, `brief`, `plan-review`,
  `close-part`, `rule-change`, `revision`.
- Scripts: `lint-rules.py` with `--stats`, `test-lint-rules.sh`, which plants
  defects for the linter, `adopt.sh`, which copies the rules into a project,
  and `cold-review.sh`.
- Two reviews by a model reader in a separate process: 89 findings, six of
  them repeats; 56 fixed, 4 rejected with a reason, 23 open. See
  `docs/cold-review-log.md`.
- Licenses: CC BY 4.0 for the rules and skills, MIT for `scripts/`.
- The `start-project` skill was run once on an empty project. It told the
  executor to delete the whole web application set when there is no
  browser client, against `docs/security.md`; the skill now names the three
  rules that go.
