---
paths:
  - "composer.json"
  - "package.json"
  - "pyproject.toml"
  - "Cargo.toml"
  - "go.mod"
  - "src/**"
---

# DRY, YAGNI and ready-made solutions

A name says that a rule exists, not what it asks for. Before a change that one
of these names touches, read that rule in `docs/ready-made.md`. Here are the
names, so it is visible what exists:

- Look for a ready-made solution first, and only then write your own
- A dependency ages even when nobody touches it
- A rule lives in one place · DRY
- Do not write ahead · YAGNI
