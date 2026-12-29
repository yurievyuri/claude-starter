#!/usr/bin/env python3
"""Document linter for the rules set (root file, .claude/rules/, docs/).

Checks what can be checked mechanically; exits 1 on any error.

  1. sections 0-18 are present in docs/, and the map in the root leads each
     number to the file that has it;
  2. every "appendix, item N" reference resolves, and every appendix item
     is referenced at least once;
  3. every docs/*.md path named in the root is in the document table
     (docs/documentation.md), and every file in docs/ matches an entry of it
     (an entry may be a pattern, like docs/brief-*.md);
  4. every rule name in a list of .claude/rules/ and in the root is a bold
     rule name in the docs/ file it points to, and every tagged rule of that
     file is in the list; a list has paths, or it loads in every session;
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

Warnings (do not fail the run): the root is over its size threshold; once
docs/structure.md exists, a list whose paths match no file; a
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
THRESHOLD = 200  # root size, lines; it loads in every session, docs/rules.md
APPENDIX = "docs/origins.md"
TABLE = "docs/documentation.md"
# Files that quote tags but hold no rules about code.
SERVICE = ("rules.md", "checklists.md", "origins.md", "non-compliance.md")
TAG = re.compile(r"\[(verified|inherited|taken on faith)\]")
RULE_TAG = re.compile(r"`\[(verified|inherited|taken on faith)\]`")
CHECK = re.compile(r"\*\*(?:[Cc]hecked\s+by|Two\s+checks|The\s+check\s+is\s+automatic)"
                   r"[^*]*\*\*")
# Documents a project writes for itself; the starter does not ship them.
PROJECT_DOCS = ("structure.md", "capabilities.md", "architecture.md",
                "prior-art.md", "findings.md", "runbook.md",
                "events-catalog.md", "brief-*.md", "plan-*.md",
                "field-report-*.md")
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
lists = sorted((REPO / ".claude" / "rules").glob("*.md"))
rule_files = [ROOT] + docs
prose_files = rule_files + [p for p in (REPO / "README.md",
                                        REPO / "CONTRIBUTING.md") if p.is_file()]

def read(name):
    path = REPO / name
    return path.read_text(encoding="utf-8") if path.is_file() else ""


# 1. sections 0-18, and the map
heads = {}
for d in docs:
    m = re.match(r"# (\d+)\. ", d.read_text(encoding="utf-8"))
    if m:
        heads[int(m.group(1))] = f"docs/{d.name}"
for n in range(19):
    row = re.search(rf"^\| {n} · [^|]*\| `(docs/[\w-]+\.md)` \|", root_text, re.M)
    if n not in heads:
        err(ROOT, 1, f"section {n} is missing")
    elif not row or row.group(1) != heads[n]:
        err(ROOT, 1, f"the map does not lead section {n} to {heads[n]}")

# 2. appendix references
items = {int(n) for n in re.findall(r"^(\d+)\. \*\*", read(APPENDIX), re.M)}
if not items:
    err(ROOT, 1, f"appendix is missing ({APPENDIX})")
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
table = set(re.findall(r"^\| `(docs/[\w.*-]+)`", read(TABLE), re.M))
for i, l in enumerate(root_lines, 1):
    for p in re.findall(r"`(docs/[\w.*-]+\.md)`", l):
        if p not in table:
            err(ROOT, i, f"{p} is not in the document table")
for d in all_docs:
    if not any(fnmatch.fnmatch(f"docs/{d.name}", entry) for entry in table):
        err(d, 1, f"file has no entry in the document table ({TABLE})")


# 4. names in the root and in .claude/rules/ against the rules in docs/
def list_items(text):
    """(line, squashed text) of every top-level list item."""
    found = []
    for n, l in enumerate(text.split("\n"), 1):
        if l.startswith("- "):
            found.append([n, l[2:]])
        elif found and l.startswith("  ") and l.strip():
            found[-1][1] += " " + l.strip()
    return [(n, squash(t).strip()) for n, t in found]


for n, item in list_items(root_text):
    name = re.match(r"\*\*(.+?)[.:]?\*\*", item)
    target = re.findall(r"`(docs/[\w-]+\.md)`", item)
    if name and (not target or "**" + name.group(1)
                 not in squash(read(target[-1]))):
        err(ROOT, n, f"no rule named '{name.group(1)}' in "
            f"{target[-1] if target else 'any docs/ file: none is named'}")

for path in lists:
    text = path.read_text(encoding="utf-8")
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    paths = re.findall(r'^  - "(.+)"$', front.group(1), re.M) if front else []
    if not paths:
        err(path, 1, "no paths: the list would load in every session")
    offset = front.group(0).count("\n") if front else 0
    body = text[len(front.group(0)):] if front else text
    target = re.search(r"`(docs/[\w-]+\.md)`", body)
    rules = squash(read(target.group(1))) if target else ""
    if not rules:
        err(path, 1, "the list has no existing docs/ target")
        continue
    names = [(n + offset, t) for n, t in list_items(body)]
    for n, name in names:
        if "**" + name.rstrip(":") not in rules:
            err(path, n, f"no rule named '{name}' in {target.group(1)}")
    for para in read(target.group(1)).split("\n\n"):
        m = re.match(r"\*\*([^*]+?)[.:]\*\* ?`\[", squash(para).strip())
        if m and not any(m.group(1).startswith(t.rstrip(":")) for _, t in names):
            err(path, 1, f"'{m.group(1)}' in {target.group(1)} is not in the list")
    # A path that matches nothing is a list nobody will see.
    if (REPO / "docs" / "structure.md").is_file() and paths:
        if not any(next(REPO.glob(g + "/*" if g.endswith("**") else g), None)
                   for p in paths for g in [p]):
            warn(path, 1, "its paths match no file, so it never loads")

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
for path in lists + project_docs + sorted((REPO / "docs" / "adr").glob("*.md")):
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
    if not TAG.search(text) or path.name.startswith("cold-review") \
            or path == ROOT or path.name in SERVICE:
        continue  # these quote tags but hold no rules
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
        if opens_rule and not TAG.search(para) and not section_tagged:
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
print(f"{len(rule_files)} rule files, {len(lists)} lists, root {len(root_lines) - 1} lines, "
      f"{len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
