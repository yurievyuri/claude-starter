#!/usr/bin/env python3
"""Return to the starter what a live project has learnt about its rules.

  python3 scripts/field-report.py --pending
      lists the incidents of docs/findings.md that have no report yet;
  python3 scripts/field-report.py docs/field-report-<date>-<word>.md
      checks one report and prints a link that opens it as a filled-in GitHub
      issue. The script sends nothing: the owner reads the text and submits it.

A report passes only when
  1. the owner has allowed it: "Field reports: on" in docs/findings.md;
  2. the incident is in the "Incidents" section of docs/findings.md, by date,
     and happened on a live project that already had these rules: not before
     "live since" and the date of adoption in CLAUDE.md;
  3. the rule it names exists in docs/, word for word;
  4. a proposed wording has been in force on the live project: a release tag
     stands after "tried since";
  5. it holds no address, link, path, key, long number or name of the project.

Where the tags cannot confirm a date, the report says so by itself.

Check 5 knows the name of the project, not the names of its clients: the last
reader is the owner. The format is in .claude/skills/field-report/SKILL.md.
Exits 1 when a report must not leave.
"""
import datetime
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

KINDS = ("held", "failed", "refuted", "missing")
FIELDS = ("kind", "rule", "file", "version", "live since", "incident", "stack")
SECTIONS = ("What broke", "What the rule did", "What to change")
LINK_LIMIT = 7500  # GitHub refuses a longer address
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
PRIVATE = (
    ("an e-mail address", re.compile(r"[\w.+-]+@[\w-]+\.\w+")),
    ("a link", re.compile(r"\b(?:https?|ssh|git|postgres(?:ql)?|mysql|redis)://\S+", re.I)),
    ("an IP address", re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")),
    ("a path on a machine", re.compile(r"(?:/(?:home|Users|var|srv|opt)/|[A-Z]:\\)\S+")),
    ("a site", re.compile(r"\b(?:[\w-]+\.)+(?:com|net|org|io|dev|app|ai|co|uk|eu|ru|"
                          r"it|de|fr|es|pt|store|shop|online|local|internal)\b", re.I)),
    ("something like a key", re.compile(
        r"\b(?=\w*\d)(?=\w*[A-Za-z])(?:\w{20,}|[\w-]{28,})\b")),
    ("a phone, a card or an account", re.compile(r"\+?\d(?:[ ()-]?\d){8,}")),
)


def squash(text):
    return re.sub(r"\s+", " ", text).strip()


def git(repo, *args):
    run = subprocess.run(["git", "-C", str(repo), *args],
                         capture_output=True, text=True)
    return run.stdout.strip() if run.returncode == 0 else ""


def day(text):
    """The date in the text, or None if there is none or it does not exist."""
    m = DATE.search(text or "")
    try:
        return datetime.date.fromisoformat(m.group(0)) if m else None
    except ValueError:
        return None


def incidents(findings):
    """[date, text] of every entry in the "Incidents" section."""
    section = re.search(r"^## [^\n]*incident[^\n]*\n(.*?)(?=^## |\Z)", findings,
                        re.M | re.S | re.I)
    found = []
    for line in (section.group(1) if section else "").split("\n"):
        m = re.match(r"\W*(\d{4}-\d{2}-\d{2})", line)
        if m:
            found.append([m.group(1), line])
        elif found:
            found[-1][1] += "\n" + line
    return found


def release_days(repo):
    out = git(repo, "for-each-ref", "refs/tags", "--format=%(creatordate:short)")
    return sorted(filter(None, map(day, out.split("\n"))))


def own_names(repo):
    """Names that give the project away: its folder and its remote."""
    names = {repo.name}
    m = re.search(r"[:/]([\w.-]+)/([\w.-]+?)(?:\.git)?$",
                  git(repo, "remote", "get-url", "origin"))
    if m:
        names.update(m.groups())
    return {n for n in names if len(n) > 3}


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    repo = Path(__file__).resolve().parent.parent
    root = repo / "CLAUDE.md"
    source = re.search(r"^Source: (https://github\.com/[\w.-]+/[\w.-]+?)\*?$",
                       root.read_text(encoding="utf-8") if root.is_file() else "", re.M)
    if not source:
        sys.exit("CLAUDE.md names no source of the rules: this is not a project "
                 "that adopted them")
    log = repo / "docs" / "findings.md"
    findings = log.read_text(encoding="utf-8") if log.is_file() else ""
    known = incidents(findings)
    allowed = re.search(r"^\W*Field reports:\W*(on|off)\b", findings, re.M | re.I)
    choice = allowed.group(1).lower() if allowed else "undecided"

    if sys.argv[1] == "--pending":
        if choice != "on":
            print(f"field reports are {choice} in docs/findings.md")
            return
        told = "\n".join(p.read_text(encoding="utf-8")
                        for p in (repo / "docs").glob("field-report-*.md"))
        told = re.findall(r"^- incident: *(\d{4}-\d{2}-\d{2})", told, re.M)
        open_ = [e for e in sorted(known) if "not reported:" not in e[1].lower()]
        # Two incidents of one day and one report: which is told is not known,
        # so both are named.
        left = [e for e in open_
                if told.count(e[0]) < sum(o[0] == e[0] for o in open_)]
        for _, entry in left:
            print(f"no report: {squash(entry)[:100]}")
        print(f"{len(known)} incidents, {len(left)} to look at")
        return

    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    fields = {k.strip().lower(): v.strip()
              for k, v in re.findall(r"^- ([a-z ]+): *(.*)$", text, re.M)}
    parts = dict(re.findall(r"^## ([^\n]+)\n(.*?)(?=^## |\Z)", text, re.M | re.S))
    errors, stated, today = [], [], datetime.date.today()
    adopted = day(next(iter(re.findall(r"^\*Rules: .*", root.read_text(
        encoding="utf-8"), re.M)), ""))

    if choice != "on":
        errors.append(f"field reports are {choice}: the owner writes "
                      '"Field reports: on" in docs/findings.md')
    for name in FIELDS:
        if not fields.get(name):
            errors.append(f"no field '{name}'")
    for name in fields.keys() - {*FIELDS, "tried since", "sent"}:
        errors.append(f"unknown field '{name}'")
    for name in SECTIONS:
        if not parts.get(name, "").strip():
            errors.append(f"section '{name}' is missing or empty")
    kind = fields.get("kind", "")
    if kind not in KINDS:
        errors.append(f"kind is '{kind}', expected one of: {', '.join(KINDS)}")

    live, broke = day(fields.get("live since")), day(fields.get("incident"))
    tags = release_days(repo)
    if not live or not broke:
        errors.append("'live since' and 'incident' are dates, YYYY-MM-DD")
    else:
        if str(broke) not in [d for d, _ in known]:
            errors.append(f"docs/findings.md has no incident dated {broke}")
        if broke > today:
            errors.append(f"the incident is in the future: {broke}")
        if broke < live:
            errors.append("the incident is older than the live project: a "
                          "report comes from live work only")
        if adopted and broke < adopted:
            errors.append(f"the rules came into the project on {adopted}, after "
                          "the incident: it says nothing about them")
        if not tags or broke < tags[0]:
            stated.append("live since")

    rule, target = fields.get("rule", ""), fields.get("file", "")
    if kind == "missing":
        if rule != "none":
            errors.append("kind 'missing' goes with 'rule: none'")
    elif rule and target:
        path = repo / target
        inside = re.fullmatch(r"docs/[\w-]+\.md", target) and path.is_file()
        if not inside or not re.search(
                r"\*\*" + re.escape(rule.rstrip(".")) + r"(?:[.:,]?\*\*| · )",
                squash(path.read_text(encoding="utf-8"))):
            errors.append(f"no rule named '{rule}' in {target}")

    if kind in ("refuted", "missing"):
        tried = day(fields.get("tried since"))
        if not tried:
            errors.append("a new wording needs 'tried since': the day it came "
                          "into force in this project")
        elif tried > today or (live and tried < live):
            errors.append("'tried since' is outside the life of the live project")
        elif not tags:
            stated.append("tried since")
        elif tags[-1] < tried:
            errors.append(f"no release since {tried}: the new wording has not "
                          "been tried on the live project yet")

    body = re.sub(r"^- sent:.*\n", "", text, flags=re.M)
    if stated:
        body = body.rstrip() + ("\n\nNot confirmed by release tags, the project's "
                                f"own statement: {', '.join(stated)}.\n")
    dateless = DATE.sub("", body)
    for what, pattern in PRIVATE:
        for hit in pattern.findall(dateless):
            errors.append(f"{what}: {hit}")
    for name in sorted(own_names(repo)):
        spelled = r"[-_. ]?".join(map(re.escape, re.split(r"[-_.]+", name)))
        if re.search(rf"(?<!\w){spelled}(?!\w)", body, re.I):
            errors.append(f"the name of the project or its owner: {name}")

    title = "Field report: " + (rule if rule != "none" else "a missing rule")
    link = f"{source.group(1)}/issues/new?title={quote(title)}&body={quote(body)}"
    if len(link) > LINK_LIMIT:
        errors.append(f"too long for a link by {len(link) - LINK_LIMIT} "
                      "characters: shorten it")
    if errors:
        for e in errors:
            print("error:", e)
        print("the report stays here")
        sys.exit(1)
    modules = sorted(p.name for p in (repo / "src").glob("*")
                     if p.is_dir() and re.search(rf"\b{re.escape(p.name)}\b", body))
    if modules:
        print("check that these names may be public:", ", ".join(modules))
    print("Checked. Nothing has been sent. Opening the link passes the text to "
          "GitHub;\nit becomes public when you press the button there:\n")
    print(link)


if __name__ == "__main__":
    main()
