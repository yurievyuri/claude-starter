# Where we are not compliant right now

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

| rule | state | price | trigger condition |
|---|---|---|---|
| "origin tags" | the appendix is "the source of every `[inherited]`", but only 16 of the 54 rule paragraphs with that tag carry a link to their item (`scripts/lint-rules.py --stats`) | in an argument about the others there is nothing to reread but memory | first argument about a rule without a link → a link to an appendix item or a downgrade to `[taken on faith]` |
| requirement 1 (header) | at least 10 rule names state a principle or a label, not damage: "Tell, Don't Ask", "Composition over inheritance", "Polymorphism over branching on type", "Immutability by default", "Decisions go in ADRs", "Least privilege", "Parameterised queries only", "Limits are declared", "The default is safe", "One identity, many channels" | the name does not say what breaks; the reader has to open the rule to learn why it exists | the next edit of such a rule for any reason → it is renamed by its damage, the pointer name with it |
| requirement 2 (header) | 167 tagged rule paragraphs, 67 explicit "checked by" markers (`scripts/lint-rules.py --stats`, 2026-12-29); part of the rest name a check inside the text (CI, linters, tests), the others rest on review and memory — while "a rule that rests on memory does not hold". The checks named are obligations on a project's code: the starter ships only the document linter | review catches it while the team is small and remembers; as the file grows it catches less and less | first violation of a rule without a check that reaches production → the rule gets a check or is deleted. **Before every rule addition — the question: what do we delete in exchange** |
| gates against shipping | the process optimises for correctness while a project dies of not shipping | zero today: there have been no releases yet | **six weeks without an external release** — a change that someone outside the team can use, an invited pilot included; not staging, not a feature switched off, not documents — counted from the last one or, while there has been none, from the first commit of code → the process is cut, not the product: the keeper proposes, the owner of the product decides; what is cut is the process around the code — the rounds of the brief, the three angles of the plan review, mutation at the closing of a part — down to what CI enforces by itself; a gate leaves CI by an edit that takes a branch and a review ("workflow"), never by a bypass; the rules about the product (security, data, transactions) are not touched; a record of the cut goes here too |

A rule comes here when it is **knowingly** not met and that is accepted for
now — not when someone intends to fix it. A row without a price and a trigger
condition is invalid. The rows above describe the rules as shipped; a
project that adopts them keeps the rows and adds its own.
A table that does not change for months on a live project is a sign the
document is not being read.
