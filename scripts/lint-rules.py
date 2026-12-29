#!/usr/bin/env python3
"""Document linter for the rules set (root file + docs/).

Checks what can be checked mechanically; exits 1 on any error.

  1. sections 0-18 are present in the root;
  2. every "appendix, item N" reference resolves, and every appendix item
     is referenced at least once;
  3. every docs/*.md path named in the root is in the document table, and
     every file in docs/ matches an entry of that table (an entry may be a
     pattern, like docs/brief-*.md);
  4. every rule name in a pointer list ("... what exists:") is a bold rule
     heading in the docs/ file that list points to;
  5. line width <= 84, except tables, checklists, quotes and author lines;
  6. no triple blank lines;
  7. English only: no Cyrillic anywhere, docs/adr/ included;
  8. the author line appears exactly once in every document of the rules;
  9. a rule tagged [verified] requires a dated entry in the "Incidents"
     section of docs/findings.md;
 10. an origin tag is not split across two lines (a reflow does that, and
     the tag then reads as missing);
 11. in the starter itself, the version in README.md is the top entry of
     CHANGELOG.md.

Checks 5, 6 and 8 apply to the rules themselves, not to the documents a
project writes for itself (PROJECT_DOCS below): those are only checked for
language and for a place in the document table.

Warnings (do not fail the run): the root is over its size threshold; a
paragraph that opens with a bold rule name and carries no origin tag, in a
file or section that has no whole-section tag. The second is a heuristic -
read the list, do not trust it blindly.

Usage: python3 scripts/lint-rules.py [--stats] [repo-root]
"""
import fnmatch
import re
import sys
from pathlib import Path

WIDTH = 84
THRESHOLD = 1200  # root size, lines; see the root's non-compliance table
TAG = re.compile(r"\[(verified|inherited|taken on faith)\]")
RULE_TAG = re.compile(r"`\[(verified|inherited|taken on faith)\]`")
CHECK = re.compile(r"\*\*(?:[Cc]hecked\s+by|Two\s+checks|The\s+check\s+is\s+automatic)"
                   r"[^*]*\*\*")
# Documents a project writes for itself; the starter does not ship them.
PROJECT_DOCS = ("structure.md", "capabilities.md", "architecture.md",
                "prior-art.md", "findings.md", "runbook.md",
                "events-catalog.md", "brief-*.md", "plan-*.md")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
STATS = "--stats" in sys.argv[1:]
REPO = Path(args[0] if args else ".").resolve()
ROOT = next((REPO / n for n in ("CLAUDE.starter.md", "CLAUDE.md")
             if (REPO / n).is_file()), None)

errors, warnings = [], []


def err(path, line, msg):
    errors.append(f"{path.relative_to(REPO)}:{line}: {msg}")


def warn(path, line, msg):
    warnings.append(f"{path.relative_to(REPO)}:{line}: {msg}")


def squash(text):
    return re.sub(r"\s+", " ", text)


if ROOT is None:
    sys.exit("no root rules file (CLAUDE.starter.md or CLAUDE.md)")

root_text = ROOT.read_text(encoding="utf-8")
root_lines = root_text.split("\n")
all_docs = sorted((REPO / "docs").glob("*.md"))
project_docs = [d for d in all_docs
                if any(fnmatch.fnmatch(d.name, p) for p in PROJECT_DOCS)]
docs = [d for d in all_docs if d not in project_docs]
rule_files = [ROOT] + docs
prose_files = rule_files + [p for p in (REPO / "README.md",
                                        REPO / "CONTRIBUTING.md") if p.is_file()]

# 1. sections 0-18
for n in range(19):
    if not re.search(rf"^## {n}\. ", root_text, re.M):
        err(ROOT, 1, f"section {n} is missing")

# 2. appendix references
app_start = next((i for i, l in enumerate(root_lines)
                  if l.startswith("## Appendix")), None)
items = set()
if app_start is None:
    err(ROOT, 1, "appendix is missing")
else:
    for l in root_lines[app_start:]:
        if l.startswith("## ") and not l.startswith("## Appendix"):
            break
        m = re.match(r"(\d+)\. \*\*", l)
        if m:
            items.add(int(m.group(1)))
used = set()
for path in rule_files:
    text = squash(path.read_text(encoding="utf-8"))
    for m in re.finditer(r"appendix, items? (\d+)(?:[–-](\d+))?", text):
        lo, hi = int(m.group(1)), int(m.group(2) or m.group(1))
        for n in range(lo, hi + 1):
            used.add(n)
            if n not in items:
                err(path, 1, f"appendix item {n} does not exist")
for n in sorted(items - used):
    err(ROOT, 1, f"appendix item {n} is never referenced")

# 3. docs paths vs the document table
table = {m for l in root_lines if l.startswith("| `docs/")
         for m in re.findall(r"^\| `(docs/[\w.*-]+)`", l)}
for i, l in enumerate(root_lines, 1):
    for p in re.findall(r"`(docs/[\w.*-]+\.md)`", l):
        if p not in table and not l.startswith("|"):
            err(ROOT, i, f"{p} is not in the document table")
for d in all_docs:
    if not any(fnmatch.fnmatch(f"docs/{d.name}", entry) for entry in table):
        err(d, 1, "file has no entry in the root's document table")

# 4. pointer lists
i = 0
while i < len(root_lines):
    if root_lines[i].rstrip().endswith("what exists:"):
        j = i
        while j > 0 and root_lines[j - 1].strip():
            j -= 1
        intro = " ".join(root_lines[j:i + 1])
        target = re.search(r"`(docs/[\w-]+\.md)`", intro)
        k = i + 1
        while k < len(root_lines) and not root_lines[k].strip():
            k += 1
        names = []
        while k < len(root_lines) and re.match(r"(- |  \S)", root_lines[k]):
            if root_lines[k].startswith("- "):
                names.append([k + 1, root_lines[k][2:].strip()])
            else:
                names[-1][1] += " " + root_lines[k].strip()
            k += 1
        if not target or not (REPO / target.group(1)).is_file():
            err(ROOT, i + 1, "pointer list has no existing docs/ target")
        else:
            body = squash((REPO / target.group(1)).read_text(encoding="utf-8"))
            for line, name in names:
                if "**" + name.rstrip(":") not in body:
                    err(ROOT, line,
                        f"no rule named '{name}' in {target.group(1)}")
        i = k
    else:
        i += 1

# 5-8. per-file checks
for path in prose_files:
    lines = path.read_text(encoding="utf-8").split("\n")
    authors = 0
    for n, l in enumerate(lines, 1):
        if l.startswith("*Author"):
            authors += 1
        exempt = l.startswith(("|", "*Author", "- [ ]", "- [x]", "      ", "> "))
        if len(l) > WIDTH and not exempt:
            err(path, n, f"line is {len(l)} wide (limit {WIDTH})")
        if re.search("[\u0400-\u04FF]", l):
            err(path, n, "Cyrillic text (the canon is English)")
        if n >= 3 and l == lines[n - 2] == lines[n - 3] == "" and n < len(lines):
            if n == 3 or lines[n - 4] != "":
                err(path, n, "triple blank line")
    if authors != 1:
        err(path, 1, f"author line appears {authors} times, expected 1")
    for n, l in enumerate(lines, 1):
        if re.search(r"`\[(taken|taken on)$", l):
            err(path, n, "origin tag is split across two lines")
# ADRs are the project's own too; they sit one level down, in docs/adr/.
for path in project_docs + sorted((REPO / "docs" / "adr").glob("*.md")):
    for n, l in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        if re.search("[\u0400-\u04FF]", l):
            err(path, n, "Cyrillic text (the canon is English)")

# 9. [verified] needs the findings file
# A tag counts after a rule's name, in brackets inside a rule, or at the start
# of a paragraph, where it covers a whole section.
verified = sum(len(re.findall(r"(?:\*\*,?\s+|^\s*|\()`\[verified\]`", para))
               for p in rule_files
               for para in p.read_text(encoding="utf-8").split("\n\n"))
findings = REPO / "docs" / "findings.md"
if verified and not findings.is_file():
    err(ROOT, 1, f"{verified} rule(s) tagged [verified], "
        "but docs/findings.md does not exist")
elif verified:
    section = re.search(r"^## [^\n]*incident.*?(?=^## |\Z)",
                        findings.read_text(encoding="utf-8"),
                        re.M | re.S | re.I)
    if not section or not re.search(r"\d{4}-\d{2}-\d{2}", section.group(0)):
        err(findings, 1, f"{verified} rule(s) tagged [verified], but the "
            "incidents section holds no dated entry")

# 11. one version of the starter in both places
readme, changes = REPO / "README.md", REPO / "CHANGELOG.md"
if ROOT.name == "CLAUDE.starter.md" and readme.is_file() and changes.is_file():
    said = re.search(r"\*\*Current version:\*\* ([\d.]*\d)",
                     readme.read_text(encoding="utf-8"))
    top = re.search(r"^## ([\d.]*\d) ", changes.read_text(encoding="utf-8"), re.M)
    if not said or not top or said.group(1) != top.group(1):
        err(readme, 1, f"version {said and said.group(1)} is not the top entry "
            f"of CHANGELOG.md ({top and top.group(1)})")

# warning: root size
if len(root_lines) - 1 > THRESHOLD:
    warn(ROOT, 1, f"root is {len(root_lines) - 1} lines, over the threshold "
         f"of {THRESHOLD}: the next edit is a deletion pass")

# warning: bold-opened paragraph without a tag
for path in rule_files:
    text = path.read_text(encoding="utf-8")
    if path != ROOT and re.search(r"`\[[a-z ]+\]` — the whole (section|file)", text):
        continue
    if not TAG.search(text) or path.name.startswith("cold-review"):
        continue  # the review files quote tags but hold no rules
    section_tagged = False
    line = 1
    for para in text.split("\n\n"):
        first = para.lstrip("\n")
        if first.startswith("## "):
            section_tagged = False
        if re.match(r"`\[[a-z ]+\]` — the whole section", first):
            section_tagged = True
        opens_rule = re.match(r"\*\*[A-Z\"“][^*]{12,}?\.\*\*", squash(first)) \
            and not first.rstrip().endswith("what exists:")
        in_service = path == ROOT and (
            line < next((i for i, l in enumerate(root_lines)
                         if l.startswith("## 0. ")), 0)
            or line > next((i for i, l in enumerate(root_lines)
                            if l.startswith("## Checklists")), 10**9))
        if opens_rule and not TAG.search(para) and not section_tagged \
                and not in_service:
            warn(path, line + 1, "rule paragraph without an origin tag: "
                 + squash(first)[:60])
        line += para.count("\n") + 2

if STATS:
    tags = {"verified": 0, "inherited": 0, "taken on faith": 0}
    checks = inherited = linked = 0
    for path in rule_files:
        text = path.read_text(encoding="utf-8")
        checks += len(CHECK.findall(text))
        for para in text.split("\n\n"):
            if not re.match(r"\s*(\*\*|- \*\*|`\[)", para):
                continue
            found = re.findall(r"(?:\*\*,?\s+|^\s*|\()" + RULE_TAG.pattern,
                               para)
            for kind in found:
                tags[kind] += 1
            if "inherited" in found:
                inherited += 1
                linked += bool(re.search(r"appendix, items? \d", squash(para)))
    print(f"root: {len(root_lines) - 1} lines (threshold {THRESHOLD})")
    print("tags on rule paragraphs: " + ", ".join(
        f"{n} [{k}]" for k, n in tags.items()))
    print(f"explicit 'checked by' markers: {checks}")
    print(f"[inherited] paragraphs with an appendix link: "
          f"{linked} of {inherited}")

for w in warnings:
    print("warning:", w)
for e in errors:
    print("error:", e)
print(f"{len(rule_files)} rule files, root {len(root_lines) - 1} lines, "
      f"{len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
