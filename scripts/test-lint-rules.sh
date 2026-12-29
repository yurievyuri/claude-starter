#!/usr/bin/env bash
# The check is checked by a fake: every defect the linter claims to catch is
# planted in a copy of the rules, and the linter must fail on it with the
# expected message. Also adopts the rules into an empty project and lints
# the result. Exits 1 if any expectation does not hold.
set -uo pipefail
SRC="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d "$SRC/.lint-test.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
FAILED=0

fresh() { rm -rf "$TMP/c"; mkdir "$TMP/c"; cp -r "$SRC/CLAUDE.starter.md" \
  "$SRC/README.md" "$SRC/CHANGELOG.md" "$SRC/CONTRIBUTING.md" "$SRC/docs" "$SRC/scripts" "$TMP/c/"
  mkdir "$TMP/c/.claude"; cp -r "$SRC/.claude/rules" "$TMP/c/.claude/"; }

# expect <name> <exit-code> <message-substring>
expect() {
  local out code
  out="$(python3 "$TMP/c/scripts/lint-rules.py" "$TMP/c" 2>&1)"; code=$?
  if [[ $code -ne $2 ]] || ! grep -qF -- "$3" <<<"$out"; then
    echo "FAIL: $1 (exit $code, wanted $2 and '$3')"; FAILED=1
  else
    echo "ok:   $1"
  fi
}

fresh; expect "clean copy passes" 0 "0 errors"

fresh; sed -i.bak 's/^# 17\. Debt/# Debt/' "$TMP/c/docs/debt.md"
expect "missing section" 1 "section 17 is missing"

fresh; sed -i.bak '/^| 17 · /s/`docs\/debt\.md`/`docs\/stacks.md`/' "$TMP/c/CLAUDE.starter.md"
expect "the map leads to another file" 1 "the map does not lead section 17"

fresh; sed -i.bak 's/^- \*\*Fix the class, not the case/- **Fix the case, not the class/' \
  "$TMP/c/CLAUDE.starter.md"
expect "a name in the root without a rule" 1 "no rule named 'Fix the case"

fresh; sed -i.bak '/^- Secrets come only from/d' "$TMP/c/.claude/rules/configuration.md"
expect "a rule missing from its list" 1 "is not in the list"

fresh; sed -i.bak '/^  - "/d' "$TMP/c/.claude/rules/tests.md"
expect "a list without paths" 1 "the list would load in every session"

fresh; mkdir -p "$TMP/c/lib/orders"; echo x > "$TMP/c/lib/orders/a"
printf '# Structure\n' > "$TMP/c/docs/structure.md"
expect "a list whose paths match nothing (warning)" 0 "rules/oop.md:1: its paths match no file"
mkdir -p "$TMP/c/src/Orders/Domain"; echo x > "$TMP/c/src/Orders/Domain/a"
if python3 "$TMP/c/scripts/lint-rules.py" "$TMP/c" 2>&1 \
    | grep -qE "rules/(oop|model)\.md:1: its paths"; then
  echo "FAIL: a list whose paths match is not reported"; FAILED=1
else
  echo "ok:   a list whose paths match is not reported"
fi

fresh; for i in $(seq 100); do printf '\nText %s.\n' "$i" >> "$TMP/c/CLAUDE.starter.md"; done
expect "an oversized root (warning)" 0 "over the threshold of 200"

fresh; sed -i.bak 's/(appendix, item 1)\./(appendix, item 41)./' "$TMP/c/docs/architecture-rules.md"
expect "dangling appendix reference" 1 "appendix item 41 does not exist"

fresh; sed -i.bak 's/^- Health is a route, not a guess$/- Health is a road, not a guess/' \
  "$TMP/c/.claude/rules/observability.md"
expect "pointer name without a rule" 1 "no rule named 'Health is a road"

fresh; printf '# x\n' > "$TMP/c/docs/stray.md"
expect "docs file outside the table" 1 "no entry in the document table"

fresh; printf '\n%0100d\n' 0 >> "$TMP/c/docs/users.md"
expect "over-wide line" 1 "wide (limit 84)"

fresh; printf '\n\xd0\x9f\xd1\x80\xd0\xb8\xd0\xb2\xd0\xb5\xd1\x82\n' >> "$TMP/c/docs/users.md"
expect "non-English text" 1 "Cyrillic text"

fresh; sed -i.bak 's/^- \[ \] modules with inward/- [x] modules with inward/' \
  "$TMP/c/docs/checklists.md"
expect "a ticked checklist item passes" 0 "0 errors"

fresh; mkdir -p "$TMP/c/docs/adr"
printf '# \xd0\xa1\xd1\x82\xd0\xb5\xd0\xba\n' > "$TMP/c/docs/adr/0001-stack.md"
expect "non-English ADR" 1 "Cyrillic text"

fresh; sed -i.bak '/^\*Author/d' "$TMP/c/docs/users.md"
expect "missing author line" 1 "author line appears 0 times"

fresh; sed -i.bak 's/^\*\*A commit is not done until it is pushed\.\*\* `\[inherited\]`/**A commit is not done until it is pushed.** `[verified]`/' \
  "$TMP/c/docs/workflow.md"
expect "verified without findings" 1 "docs/findings.md does not exist"

sed -i.bak 's/^\*\*A commit is not done until it is pushed\.\*\* `\[inherited\]`/**A commit is not done until it is pushed.** `[verified]`/' \
  "$TMP/c/docs/workflow.md"
printf '# Findings\n\n## Incidents\n\n## Revisions\n\n2026-01-01: none\n' > "$TMP/c/docs/findings.md"
expect "verified without an incident" 1 "holds no dated entry"
printf '# Findings\n\n## Incidents\n\n2026-01-01: a push was lost\n' > "$TMP/c/docs/findings.md"
expect "verified with an incident passes" 0 "0 errors"

fresh; printf '\n**A planted rule with a broken tag.** `[taken on\nfaith]` Text.\n' >> "$TMP/c/docs/users.md"
expect "origin tag split across lines" 1 "origin tag is split across two lines"

fresh; sed -i.bak 's/^\*\*A commit is not done until it is pushed\.\*\* `\[inherited\]`/**A commit is not done until it is pushed.**/' \
  "$TMP/c/docs/workflow.md"
expect "rule without a tag (warning)" 0 "rule paragraph without an origin tag"

# docs/api-contract.md has a tag for the whole section: it covers a rule that
# carries none, and a rule's own tag is still read.
fresh; printf '\n**A planted rule under the tag of its section.** Text.\n' >> "$TMP/c/docs/api-contract.md"
expect "a section tag covers its rules" 0 "0 errors, 0 warnings"

fresh; printf '\n**A planted rule with a tag of its own.** `[verified]` Text.\n' >> "$TMP/c/docs/api-contract.md"
expect "a rule's own tag overrides the section's" 1 "docs/findings.md does not exist"

fresh; sed -i.bak '0,/`\[taken on faith\]` — the whole section/s//`[verified]` — the whole section/' \
  "$TMP/c/docs/api-contract.md"
expect "a verified tag on a whole section" 1 "docs/findings.md does not exist"

fresh; sed -i.bak 's/^\(\*\*Current version:\*\*\) [0-9.]*[0-9]/\1 99.0.0/' "$TMP/c/README.md"
expect "README and CHANGELOG disagree on the version" 1 "is not the top entry"

# The task package holds the ADR that was named, not one with a similar name.
fresh; mkdir -p "$TMP/c/docs/adr"
echo "# another decision" > "$TMP/c/docs/adr/0002-orders.md"
echo "# the brief and the plan" > "$TMP/c/docs/adr/0003-orders.md"
pkg() { (cd "$TMP/c" && GIT_CEILING_DIRECTORIES="$TMP" COLD_REVIEW_PACKAGE="$TMP/c/$1.txt" \
  bash scripts/cold-review.sh min "$2" >/dev/null 2>&1); }
if pkg a docs/adr/0003-orders.md && grep -q "FILE: docs/adr/0003" "$TMP/c/a.txt" \
    && ! grep -q "FILE: docs/adr/0002" "$TMP/c/a.txt" \
    && ! pkg b docs/adr/0009-orders.md; then
  echo "ok:   the task package holds the ADR that was named"
else
  echo "FAIL: the task package holds the ADR that was named"; FAILED=1
fi

# Adoption: an empty project gets a set that lints clean, and a project's own
# documents do not trip the checks meant for the rules.
mkdir "$TMP/p"
if bash "$SRC/scripts/adopt.sh" "$TMP/p" >/dev/null 2>&1; then
  echo "ok:   adopt into an empty project"
else
  echo "FAIL: adopt into an empty project"; FAILED=1
fi
if grep -q "^\*Rules: Claude Starter $(sed -n 's/^## \([0-9][0-9.]*\) .*/\1/p' "$SRC/CHANGELOG.md" | sed -n 1p)[ ,]" \
    "$TMP/p/CLAUDE.md"; then
  echo "ok:   the project knows the version of its rules"
else
  echo "FAIL: the project knows the version of its rules"; FAILED=1
fi
rm -rf "$TMP/c"; mv "$TMP/p" "$TMP/c"
printf '# Brief\n\n%0100d\n' 0 > "$TMP/c/docs/brief-orders.md"
printf '# Findings\n' > "$TMP/c/docs/findings.md"
expect "project documents are not held to rule checks" 0 "0 errors"
if bash "$SRC/scripts/adopt.sh" "$TMP/c" >/dev/null 2>&1; then
  echo "FAIL: adopt must refuse to overwrite"; FAILED=1
else
  echo "ok:   adopt refuses to overwrite"
fi

# A field report leaves only from a live project, and without private data.
report() { # report <file> [sed expression] - a good report, then spoiled
  cat > "$TMP/f/docs/$1" <<'R'
# Field report

- kind: refuted
- rule: The external step
- file: docs/events.md
- version: Claude Starter
- live since: 2026-02-01
- incident: 2026-03-02
- tried since: 2026-03-05
- stack: PHP, PostgreSQL
- sent: no

## What broke

A charge was repeated after a timeout.

## What the rule did

Nothing: the reconciliation read the wrong state.

## What to change

Name the state that the reconciliation reads.
R
  [[ -z "${2:-}" ]] || sed -i.bak "$2" "$TMP/f/docs/$1"
}
# field <name> <exit-code> <message-substring> <argument>
field() {
  local out code
  out="$(cd "$TMP/f" && python3 scripts/field-report.py "$4" 2>&1)"; code=$?
  if [[ $code -ne $2 ]] || ! grep -qF -- "$3" <<<"$out"; then
    echo "FAIL: report: $1 (exit $code, wanted $2 and '$3')"; FAILED=1
  else
    echo "ok:   report: $1"
  fi
}
tag() { GIT_COMMITTER_DATE="$2T12:00:00" git -C "$TMP/f" -c user.name=t \
  -c user.email=t@t tag -a "$1" -m "$1"; }
R=docs/field-report-2026-03-02-charge.md
mkdir -p "$TMP/f"; bash "$SRC/scripts/adopt.sh" "$TMP/f" >/dev/null
sed -i.bak 's/, adopted [0-9-]*/, adopted 2026-01-15/' "$TMP/f/CLAUDE.md"
git -C "$TMP/f" init -q; git -C "$TMP/f" remote add origin https://github.com/acme-ltd/paydesk.git
git -C "$TMP/f" -c user.name=t -c user.email=t@t commit -q --allow-empty -m start
printf '# Findings\n\nField reports: on\n\n## Incidents\n\n- 2026-03-02: double charge. The external step.\n- 2026-03-09: a typo.\n  not reported: no rule is concerned\n- 2026-04-01: a lost job.\n- 2025-12-01: before the rules.\n  not reported: the rules came later\n' \
  > "$TMP/f/docs/findings.md"
report "${R#docs/}"; field "without tags the dates are a statement" 0 "statement%3A%20live%20since%2C%20tried%20since" "$R"
tag v1.0.0 2026-02-01
field "a wording that no release went out with" 1 "has not been tried on the live project" "$R"
tag v1.0.1 2026-03-10; field "a good report gets a link" 0 "claude-starter/issues/new?title=" "$R"
field "incidents without a report" 0 "4 incidents, 1 to look at" --pending
if python3 "$TMP/f/scripts/lint-rules.py" "$TMP/f" >/dev/null; then
  echo "ok:   report: the linter accepts it in docs/"
else
  echo "FAIL: report: the linter accepts it in docs/"; FAILED=1
fi
report "${R#docs/}" 's/^- incident: .*/- incident: 2026-03-03/'
field "an incident that is not in the log" 1 "has no incident dated 2026-03-03" "$R"
report "${R#docs/}" 's/^- live since: .*/- live since: 2026-03-04/'
field "an incident before the project was live" 1 "older than the live project" "$R"
report "${R#docs/}" 's/^- rule: .*/- rule: The internal step/'
field "a rule that does not exist" 1 "no rule named 'The internal step'" "$R"
report "${R#docs/}" 's/^A charge was/Anna@client.example: a charge was/'
field "an e-mail address" 1 "an e-mail address" "$R"
report "${R#docs/}" 's/^A charge was/In PayDesk a charge was/'
field "the name of the project" 1 "the name of the project or its owner: paydesk" "$R"
report "${R#docs/}" 's/^A charge was/On www.client.com a charge was/'
field "a site without https" 1 "a site: www.client.com" "$R"
report "${R#docs/}" 's/^A charge was/AKIAIOSFODNN7EXAMPLE: a charge was/'
field "a short key" 1 "something like a key" "$R"
report "${R#docs/}" 's/^A charge was/Card 4111 1111 1111 1111: a charge was/'
field "a card number" 1 "a phone, a card or an account" "$R"
report "${R#docs/}" 's/^- rule: .*/- rule: The external/'
field "a piece of a rule's name" 1 "no rule named 'The external'" "$R"
report "${R#docs/}" 's/^- live since: .*/- live since: 2025-01-01/; s/^- incident: .*/- incident: 2025-12-01/'
field "an incident before the rules were adopted" 1 "it says nothing about them" "$R"
report "${R#docs/}"; printf -- '- 2026-03-02: a second one the same day.\n' >> "$TMP/f/docs/findings.md"
field "a second incident of the same day is not lost" 0 "5 incidents, 3 to look at" --pending
report "${R#docs/}"; sed -i.bak 's/^Field reports: on/Field reports: off/' "$TMP/f/docs/findings.md"
field "the owner said no" 1 "field reports are off" "$R"

exit $FAILED
