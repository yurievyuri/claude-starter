# Working in this repository

This repository is a rules starter, not an application: `CLAUDE.starter.md`
is the product, and it becomes `CLAUDE.md` in the projects that adopt it.

When editing the rules here, follow @CONTRIBUTING.md and use the
`rule-change` skill. Run `python3 scripts/lint-rules.py` before and after
every edit; CI runs the same check.

Do not apply the code rules of `CLAUDE.starter.md` to this repository —
there is no application code here. The lists in `.claude/rules/` may load
when you open `README.md` or `CHANGELOG.md`; they are the product too.
