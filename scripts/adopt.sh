#!/usr/bin/env bash
# Copy the rules into a project: the root as CLAUDE.md, docs/, the
# name lists of .claude/rules/, the three scripts, the skills and the cold-review command. Nothing is overwritten.
#
# Usage: scripts/adopt.sh <project-dir>
set -euo pipefail
SRC="$(cd "$(dirname "$0")/.." && pwd)"
DST="${1:?usage: scripts/adopt.sh <project-dir>}"
[[ -d "$DST" ]] || { echo "$DST is not a directory" >&2; exit 1; }
DST="$(cd "$DST" && pwd)"
[[ "$DST" != "$SRC" ]] || { echo "target is the starter itself" >&2; exit 1; }

FILES=(scripts/lint-rules.py scripts/cold-review.sh scripts/field-report.py
       .claude/commands/cold-review.md)
while IFS= read -r f; do FILES+=("$f"); done < <(
  cd "$SRC" && find docs -maxdepth 1 -name '*.md' | sort
  cd "$SRC" && find .claude/rules -name '*.md' | sort
  cd "$SRC" && find .claude/skills -name SKILL.md | sort)

# Refuse before copying anything, so a failed run leaves no half-set behind.
[[ ! -e "$DST/CLAUDE.md" ]] || { echo "exists: $DST/CLAUDE.md" >&2; exit 1; }
for f in "${FILES[@]}"; do
  [[ ! -e "$DST/$f" ]] || { echo "exists: $DST/$f" >&2; exit 1; }
done

# The version travels with the copy, or in half a year nobody knows which
# rules the project lives by and what has changed since.
VERSION="$(sed -n 's/^## \([0-9][0-9.]*\) .*/\1/p' "$SRC/CHANGELOG.md" | sed -n 1p)"
[[ -n "$VERSION" ]] || { echo "no version in $SRC/CHANGELOG.md" >&2; exit 1; }
STAMP="*Rules: Claude Starter $VERSION, adopted $(date +%F)."
if [[ "$(git -C "$SRC" rev-parse --show-toplevel 2>/dev/null)" == "$SRC" ]]; then
  STAMP="*Rules: Claude Starter $VERSION ($(git -C "$SRC" rev-parse --short HEAD)), adopted $(date +%F)."
fi
awk -v stamp="$STAMP" '
  { print }
  !done && /^\*Author/ { author = 1 }
  author && !done && /\*$/ {
    print ""; print stamp
    print "Source: https://github.com/yurievyuri/claude-starter*"; done = 1 }
' "$SRC/CLAUDE.starter.md" > "$DST/CLAUDE.md"
grep -q '^\*Rules: Claude Starter' "$DST/CLAUDE.md" \
  || { echo "the version did not get into CLAUDE.md" >&2; exit 1; }
for f in "${FILES[@]}"; do
  mkdir -p "$DST/$(dirname "$f")"
  cp "$SRC/$f" "$DST/$f"
done

# The licences ask for their notices to travel with the copies: CC BY 4.0
# for the rules and skills, MIT for the scripts.
[[ -e "$DST/docs/LICENSE-rules.txt" ]] || cp "$SRC/LICENSE" "$DST/docs/LICENSE-rules.txt"
[[ -e "$DST/scripts/LICENSE-rules-scripts.txt" ]] \
  || cp "$SRC/scripts/LICENSE" "$DST/scripts/LICENSE-rules-scripts.txt"

# The log holds the starter's own reviews; a project starts with an empty one.
{
  sed -n '1,5p' "$SRC/docs/cold-review-log.md"
  echo
  echo "No reviews yet."
} > "$DST/docs/cold-review-log.md"

python3 "$DST/scripts/lint-rules.py" "$DST"
echo "adopted into $DST - next: the start-project skill, or 'Step zero' in docs/checklists.md"
