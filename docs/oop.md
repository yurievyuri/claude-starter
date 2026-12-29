# 8. OOP · encapsulation, composition, polymorphism

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

The names of these rules are in `.claude/rules/oop.md`: Claude Code loads that
list when it opens such code. What the tags `[verified]`, `[inherited]` and
`[taken on faith]` mean is in `docs/rules.md`. A section named in quotes is
found by the map in the root file; "appendix, item N" is in `docs/origins.md`.

`[taken on faith]` — the whole section: classics, not bought with a mistake
of ours.

**An object is responsible for its own state.** Outward goes behaviour, not
fields. A public setter is an invitation to restore the invariant somewhere
else, and one day it will be restored wrongly.

**Tell, Don't Ask.** `order.confirm()`, not a status check and an assignment
on the caller's side: "asked and decided outside" is a rule that has left the
type it belongs to.

**Do not reach through objects · Law of Demeter.** `a.b().c().d()` ties the
caller to someone else's structure.

**An anaemic model is not a model.** A type made of fields plus a service made
of procedures is a struct and functions with ceremony. Data and rules live
together ("model and data").

**Composition over inheritance.** Inheritance is for substitution (LSP,
"tests"), not for reuse; decorators stack, a hierarchy does not.

**Polymorphism over branching on type.** A `switch` on the kind of entity in
three places is a missed port. The exception is a closed set of variants (a
sum type) whose exhaustiveness is checked by the compiler or a linter: there a
`switch` is more honest than a hierarchy.

**Immutability by default.** Mutable shared state is the source of races and
of the question "who changed this".

**Checked by:** a linter, tools by stack in `docs/stacks.md`: final and
read-only by default, a cap on inheritance depth (the number is set once in
the linter's configuration: the lowest the framework's own base classes
allow), exhaustive branching over a closed set. In a language without classes
(Go, Rust) the inheritance rules do not apply; the rest do. Public setters in
`Domain/` and call chains through foreign objects have no stock rule in any
stack — a custom linter rule, or review until one is written. "Tell, Don't
Ask" and the anaemic model have no mechanical check: they are a review
question, and that is their limit.
