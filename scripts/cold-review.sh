#!/usr/bin/env bash
# Cold review runner. Spawns a FRESH headless Claude context (`claude -p`)
# so the reviewer has no session history: coldness is a property of the
# process boundary, not of a promise. See docs/cold-review.md for the why.
#
# Usage:
#   scripts/cold-review.sh full            # document, full package
#   scripts/cold-review.sh min             # document, subject only
#   scripts/cold-review.sh full <feature>  # task: brief+plan+registry+structure+prior-art
#   scripts/cold-review.sh min <feature>   # task: brief+plan only
#       # <feature> may be the path of an ADR that holds the brief and plan
#   COLD_REVIEW_PACKAGE=out.md scripts/cold-review.sh full
#       # no run: write the reader text and the package to out.md, to hand
#       # to a reader this script cannot start (a person, another model)
#   COLD_REVIEW_PACKAGE=out/ scripts/cold-review.sh full
#       # the same as a folder: the reader text as README.md, the files
#       # at their paths — to publish as a branch and hand over a link
#
# Output goes to stdout and docs/cold-review-runs/. A human curates findings
# into docs/cold-review-log.md; the fix/reject verdict is never automated.

set -euo pipefail
cd "$(git rev-parse --show-toplevel 2>/dev/null || pwd)"

MODE="${1:?usage: cold-review.sh full|min [feature]}"
FEATURE="${2:-}"
HANDOFF="docs/cold-review-handoff.md"
ROOT="CLAUDE.starter.md" # the starter repo; an adopting project uses CLAUDE.md
[[ -f "$ROOT" ]] || ROOT="CLAUDE.md"
RUNS="docs/cold-review-runs"

[[ "$MODE" == "full" || "$MODE" == "min" ]] || { echo "mode must be full|min" >&2; exit 1; }
[[ -f "$HANDOFF" ]] || { echo "missing $HANDOFF" >&2; exit 1; }

# The reviewer text lives ONLY in the handoff file — single source of truth.
KIND="document"; [[ -z "$FEATURE" ]] || KIND="task"
PROMPT="$(awk -v k="$KIND" '$0 ~ "^## Text for the reader: " k {f=1;next}
                            /^## /{f=0} f' "$HANDOFF")"
[[ -n "$PROMPT" ]] || { echo "reviewer text ($KIND) not found in $HANDOFF" >&2; exit 1; }

declare -a FILES
if [[ -z "$FEATURE" ]]; then
  SUBJECT="document"
  if [[ "$MODE" == "full" ]]; then
    FILES=("$ROOT")
    while IFS= read -r f; do FILES+=("$f"); done \
      < <(find .claude/rules -name '*.md' 2>/dev/null | sort
          find docs -maxdepth 1 -name '*.md' ! -name 'cold-review-log.md' | sort)
  else
    FILES=("$ROOT")
  fi
else
  SUBJECT="task-$FEATURE"
  # The subject: the brief and the plan, or the one ADR that holds both,
  # named by its path - a guess by the name can pick another decision.
  TASK=("docs/brief-$FEATURE.md" "docs/plan-$FEATURE.md")
  if [[ "$FEATURE" == docs/adr/*.md ]]; then
    [[ -f "$FEATURE" ]] || { echo "missing $FEATURE" >&2; exit 1; }
    TASK=("$FEATURE"); SUBJECT="task-$(basename "$FEATURE" .md)"
  fi
  if [[ "$MODE" == "full" ]]; then
    FILES=("$ROOT")
    while IFS= read -r f; do FILES+=("$f"); done \
      < <(find .claude/rules -name '*.md' 2>/dev/null | sort
          find docs -maxdepth 1 -name '*.md' ! -name 'cold-review-log.md' \
            ! -name 'brief-*' ! -name 'plan-*' | sort)
    FILES+=("${TASK[@]}")
    # The ADRs the plan cites travel with it.
    while IFS= read -r f; do
      [[ ! -f "$f" || " ${FILES[*]} " == *" $f "* ]] || FILES+=("$f")
    done < <(grep -ohE 'docs/adr/[A-Za-z0-9._-]+\.md' "${TASK[@]}" \
            2>/dev/null | sort -u)
    for f in docs/capabilities.md docs/structure.md docs/prior-art.md; do
      [[ " ${FILES[*]} " == *" $f "* ]] || FILES+=("$f")
    done
  else
    FILES=("${TASK[@]}")
  fi
fi

# Anchor guard: past findings must never reach the reviewer.
for f in "${FILES[@]}"; do
  [[ "$f" == *cold-review-log* || "$f" == *cold-review-runs* ]] \
    && { echo "log leaked into package: $f" >&2; exit 1; }
done

# Full mode: every file must exist. Min mode: absence is part of the probe.
PKG=""
for f in "${FILES[@]}"; do
  if [[ -f "$f" ]]; then
    PKG+=$'\n\n===== FILE: '"$f"$' =====\n'"$(cat "$f")"
  elif [[ "$MODE" == "full" ]]; then
    echo "missing $f (required in full mode)" >&2; exit 1
  else
    PKG+=$'\n\n===== FILE: '"$f"$' (absent in package) =====\n'
  fi
done

if [[ "${COLD_REVIEW_PACKAGE:-}" == */ ]]; then
  DIR="${COLD_REVIEW_PACKAGE%/}"
  [[ -z "$(ls -A "$DIR" 2>/dev/null)" ]] || { echo "$DIR is not empty" >&2; exit 1; }
  mkdir -p "$DIR"
  for f in "${FILES[@]}"; do
    [[ -f "$f" ]] || continue
    mkdir -p "$DIR/$(dirname "$f")"; cp "$f" "$DIR/$f"
  done
  {
    echo "# Instructions for the reader"
    echo
    echo "The attached files are every other file in this folder, ${#FILES[@]}"
    echo "in all: \`$ROOT\`, \`.claude/rules/\` and \`docs/\`. Read each of them in full"
    echo "before you answer. Do not look outside this folder: no other branch, no"
    echo "history, no web search."
    printf '%s\n' "$PROMPT"
  } > "$DIR/README.md"
  echo "package written: $DIR/ (${#FILES[@]} files and README.md) — the answer" \
       "goes to $RUNS/ by hand, then into docs/cold-review-log.md" >&2
  exit 0
elif [[ -n "${COLD_REVIEW_PACKAGE:-}" ]]; then
  printf '%s' "$PROMPT$PKG" > "$COLD_REVIEW_PACKAGE"
  echo "package written: $COLD_REVIEW_PACKAGE (${#FILES[@]} files) — the" \
       "answer goes to $RUNS/ by hand, then into docs/cold-review-log.md" >&2
  exit 0
fi

mkdir -p "$RUNS"
COLD="$(mktemp -d)"; trap 'rm -rf "$COLD"' EXIT
# Commit and time in the name: a second run on the same day must not
# overwrite the first.
OUT="$RUNS/$(date +%F-%H%M)-$MODE-$SUBJECT-$(git rev-parse --short HEAD 2>/dev/null || echo nogit).md"
{
  echo "# Cold review run"
  echo "date: $(date +%F) · mode: $MODE · subject: $SUBJECT"
  echo "commit: $(git rev-parse --short HEAD 2>/dev/null || echo n/a) · reviewer: model (headless)"
  echo
  # An empty directory: the reviewer must not load this repository's own
  # CLAUDE.md or skills, or the run is warm.
  printf '%s' "$PROMPT$PKG" | (cd "$COLD" && claude -p)
} | tee "$OUT"

echo >&2
echo "saved: $OUT — curate into docs/cold-review-log.md; the verdict is yours." >&2
