---
name: field-report
description: Draft a report to the authors of these rules after an incident on a live project - a rule that held, failed, was refuted or was missing. Use when an incident is written in docs/findings.md of a project that has users, at a calendar revision, or when asked to contribute back to Claude Starter.
---

# Field report

The rule is in `docs/documentation.md`, "A lesson that stays in one project is
paid for again in the next". You draft and check; the owner sends.

1. **May anything leave?** Look for "Field reports: on" in `docs/findings.md`.
   "off" - stop. No such line - ask the owner once and write the answer down;
   until then draft nothing.
2. **What is pending.** Run `python3 scripts/field-report.py --pending`. One
   report per incident. An incident that has nothing to do with the rules gets
   "not reported: <reason>" in its entry.
3. **Draft** `docs/field-report-<date>-<word>.md`, up to a page, in English:

   ```
   # Field report

   - kind: held
   - rule: The external step
   - file: docs/events.md
   - version: Claude Starter 0.7.0 (commit)
   - live since: 2027-01-10
   - incident: 2027-03-02
   - stack: PHP 8.5, PostgreSQL 18
   - sent: no

   ## What broke
   ## What the rule did
   ## What to change
   ```

   `kind`: **held** - the rule or its check stopped the damage; **failed** - the
   rule was followed and the damage happened, or its check stayed silent;
   **refuted** - following the rule did the damage; **missing** - no rule covers
   it (`rule: none`, `file` - where it belongs). `refuted` and `missing` propose
   a wording and add `- tried since: <date>`, the day it came into force here:
   a wording that no release has gone out with is not proposed yet. `version` is
   at the top of `CLAUDE.md`. "What to change" may be "nothing".
4. **Take out what is not yours to publish**: names of the project, its clients
   and people, addresses, amounts, code, log lines. Describe the shape: "a
   charge was repeated after a timeout", not whose. The incident's cause must
   stay true; if it cannot be told without a secret, do not report it.
5. **Check** with `python3 scripts/field-report.py <file>` and fix what it
   names. Its search for private data is a net, not a guarantee.
6. **Hand over** the text and the link. The owner reads it and presses the
   button on GitHub. Do not submit it yourself, by any tool, without the
   owner's word on this very text.
7. After that, write the issue's address into `sent:`.

## Report

Say what is ready to send, what the script refused and why, and which incidents
stay unreported.
