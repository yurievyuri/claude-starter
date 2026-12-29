# 0. Language · English by default, i18n

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

The names of these rules are in `.claude/rules/language.md`: Claude Code loads
that list when it opens such code. What the tags `[verified]`, `[inherited]`
and `[taken on faith]` mean is in `docs/rules.md`. A section named in quotes
is found by the map in the root file; "appendix, item N" is in
`docs/origins.md`.

**Everything produced while working is in English.** `[taken on faith]` Code,
names, comments, commits, branches, PRs, log messages, API schemas, ADRs, the
repository's working documentation (`structure.md`, `capabilities.md`,
`architecture.md`, `prior-art.md`, `runbook.md`, `brief-*.md`, `plan-*.md`, the
specification) — English. The boundary runs along the artifact, not the author:
discussed in another language — written down in English, translation is part of
the edit. Outside the rule are translations in language files, quotations of
evidence and content that appears during operation. The repository is read by
tools and by people who were not in the discussion; a mixed language gives greps
that find half the cases.

**Not a single user-visible string in code · i18n.** `[taken on faith]`
Interface texts come only through a language file and a key:
`checkout.payment.declined`, not `"Payment declined"` at the call site.

- base locale `en` — from the first screen; "we'll extract it later" means
  "never";
- the key describes the meaning (`error.session.expired`), not the text;
- **files per locale, one format per project** (`resources/lang/<locale>/`),
  locale by BCP 47 (`en`, `pt-BR`); keys are hierarchical and identical across
  locales, key order is stable, otherwise translation diffs are unreadable;
- **translation is data, not code:** no logic, no markup, no concatenation in
  values; a missing key falls back to the base locale and leaves a `warning` in
  the log with the locale and the key, rather than showing the user the key
  itself;
- assembling phrases from pieces is forbidden — another language has another
  word order; number and gender go through ICU MessageFormat/plurals;
- date, time, number, currency — formatted by locale;
- **checked by:** a linter catches a string literal headed for the interface;
  a test fails on a key missing from the base locale.

**Text boundaries are three, and they do not mix:** `[taken on faith]`
**interface** texts — in language files, in the repository; **content created
during operation** (a mailing template, a tariff description) — in the
database ("configuration"); **technical texts** (logs, developer-facing
errors, machine codes) — English and never translated at all.
