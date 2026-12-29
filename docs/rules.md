# How the rules work

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

**A rule is named by the damage it prevents**; the principle it expresses comes
after the dot. A month later "follow ISP" is gone from memory, but "an
implementation must not write a stub for a method nobody will call on it"
stays.

Requirements for any rule here:

1. **named by damage** — what exactly breaks, not which principle is violated;
2. **has a check** — a linter, a test, a hook, a build. A rule that rests on
   memory does not hold;
3. **tagged with its origin** — see below. A rule without a tag is a
   **defect of the document**, not a strong rule.

## Origin tags

| tag | meaning | how to treat it |
|---|---|---|
| `[verified]` | confirmed by an incident **in the project using these rules**; entry in `docs/findings.md` | arguing is expensive — read the entry first |
| `[inherited]` | bought with a mistake on a **previous** project, not verified here | you may trust it; checking is worth it |
| `[taken on faith]` | from general practice, confirmed by nothing of ours | arguing is cheap, changing is easy |

A tag **is promoted only by an incident**: `[taken on faith]` or `[inherited]` →
`[verified]` after the incident the rule was needed for, with an entry in
`docs/findings.md`. **The entry is three lines, the same day:** date, what
broke, which rule. Essays get written later or never, and "later" here means
"never": the long form of the entry is the main reason `[verified]` stays empty
and the whole tagging mechanism becomes decoration. The reverse move also
happens: a refuted rule is rewritten, not silently deleted, and the new wording
takes the tag its own evidence supports. A tag on a whole section or file covers
every rule in it; a rule's own tag overrides it.

`docs/findings.md` is the project's dated log, in five sections: the keeper and
the calendar at the top; incidents (three lines each); deletions (one line);
revisions (the date, who ran it, the outcome per item); experiments (the format
is in `docs/measurements.md`). The starter ships without it: a project creates
it on adoption ("step zero") with the keeper — by default whoever brought the
rules in — and the first dates of the calendar. The starter's own keeper is its
author.

**A rule whose damage is no longer possible is deleted.** A refuted rule is
rewritten — that is about content; this is about the subject: the stack is
gone, the subsystem disappeared, the class of errors fell away. Deletion comes
with one line in `docs/findings.md`: what was removed and why the damage is
impossible. A file that can grow and hide but not forget always grows. **The
root has a weight threshold, 200 lines (the linter warns)**: it loads in every
session, and [the documentation of Claude
Code](https://code.claude.com/docs/en/memory) advises that figure, because a
longer file is followed less well. At the threshold the deletion pass comes
first, before moving anything to `docs/`: moving dead rules costs more than
deleting them. The appendix, `docs/origins.md`, keeps the incidents of the
previous project — the source of every `[inherited]`.

A new section or rule added without a tag is unfinished work. The document
linter in CI ("workflow") is our own script, `scripts/lint-rules.py`; it walks
the root together with `docs/` and `.claude/rules/`. It **fails** on a
reference of the form "(appendix, item N)" to a missing item, on a rule name
in the root or in `.claude/rules/` that has no rule in `docs/`, on a rule in
`docs/` that its list does not name, and on a `[verified]` tag while
`docs/findings.md` holds no dated incident; a rule paragraph without a tag is
a **warning**, because that check is a heuristic. In the starter repository
the linter itself is checked by planted defects; `--stats` prints the counts
this document cites about itself. Only the service files carry no tags: this
one, the checklists, the appendix, the non-compliance table and the digest
`docs/verification-without-ritual.md` — they hold no rules **about code**,
only requirements for the document itself. Nor do the root and
`.claude/rules/`: they hold rule names, and the rules with their tags are in
`docs/`.

## How to read this for your stack

The rules name checks; the tools that perform them are in one table,
`docs/stacks.md` — PHP, TypeScript, Python, Rust. **Once the stack is chosen,
keep every column you use and delete the others**; another stack adds a
column. In the starter repository `scripts/adopt.sh` copies the root into a
project as `CLAUDE.md`, with `docs/`, `.claude/rules/`, the scripts and the
skills; the same text serves both, and until the table is collapsed it speaks
of four stacks. Where the text says "build" or "compilation", it means **any
check that fails the work before merge**: the compiler if there is one;
otherwise a linter or a test in CI.

## What lives where

**There are three places, by how often a rule is needed.** The root,
`CLAUDE.md`, loads in every session: the rules that are broken first, one or
two lines each, and the map. `.claude/rules/` loads by the path of the file
that is opened: only the names of the rules for that code. `docs/` is read on
demand: the full text, once. A rule is changed in `docs/`; the other two
follow it, and the linter compares the names.

**A list that never loads is a rule nobody has seen.** The paths in
`.claude/rules/` follow the tree in "one capability". A project with other
folder names changes the paths on the first day; an edit made by a shell
command, or another assistant, loads nothing — then the map in the root leads
to the file. **Checked by:** the report of a closed part names the files of
rules read for it; once `docs/structure.md` exists, the linter warns about a
list whose paths match no file.

**References go by the name of a section or of a rule, not by number**
("observability", "model and data"): sections can be reordered and new ones
inserted without renumbering anything. Numbers in headings are for navigation
only. The non-compliance table, `docs/non-compliance.md`, is mandatory to fill
in: a document that describes only achievements lies.

**Some words mean one thing each.** An *ADR* is an architecture decision record,
one file per decision ("documentation"). A *consumer* is whoever calls the
system from outside: a person through a channel or a program through the API.
The *Composition Root* is the one place where the object graph is assembled. A
*milestone* is an event that must be logged ("observability"). The *pass* is the
one check of access ("model and data"). The *core* is what modules and
implementations share: policies and the contracts of ports. A check is *checked
by a fake* when a known-bad input is planted and the check must fail on it
("tests").

**A number the rules leave open is the project's.** It is written where
the rule says; where the rule names no place, in the ADR of the capability
that first needs it.
