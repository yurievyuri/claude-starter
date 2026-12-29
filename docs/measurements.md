# Experiments on the environment's behaviour

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).
Questions about the rules and proposed edits go there too.*

Moved out of the root rules file ("measurements"): the root keeps the rule
names; here is how to run the experiment itself. The rules below are needed
only when we measure **the environment's behaviour** (build, cache, proxy,
execution time, consumption), not the behaviour of our own code — tests exist
for the latter.

What returns to the root is the conclusion of an experiment, one line in the
rule it changes; the procedure stays here. The condition: a second such
experiment in a quarter, or the first decision made on its numbers.

**A number without its measurement conditions is not a number.**
`[inherited]` Version, volume, hardware, cold or warm run — otherwise there
is nothing to repeat the number with and nothing to compare it against.

**A measurement contradicting a green test is suspected first.**
`[inherited]` The conclusion is not voiced before the control, and the
control is named together with the conclusion: a probe reading the wrong
thing cost hours of confidently wrong conclusions, with a control that cost
one command (appendix, item 14).

**A simulation of the system is not evidence about the system.**
`[inherited]` Answering "how would X behave on this data", measure the
artifact X leaves — the table, the markup, the log — not your own copy of
its logic; check the copy first on a case with a known answer (appendix,
item 15) — the same fake-based check as for tests ("tests").

**Narrowing down without a rebuild from scratch is not narrowing down.**
`[inherited]` The experiment starts from a clean tree and is repeated on a
clean one both times — otherwise what gets compared is not the conditions
but two builds (root file, appendix, item 12: "memory corruption in the
compiler" whose cause was stale incremental build state, while the
workaround lived in the code for half a day).

**Measure the identity you are checking.** `[inherited]`
Remove the intermediaries that can substitute the property: a parent
process, a cache, a proxy, a warm build. Otherwise you get a correct
measurement of the wrong thing.

**A negative result is recorded on a par with a positive one.**
`[inherited]` Where exactly: in `docs/findings.md`, section "experiments",
if the experiment was run on the live system or the real environment; a
comparison on paper goes in an ADR. The procedure for handling
what is refuted is one for the whole project and is described in the root
file ("documentation"): the refuted is marked together with a note on what
was wrong with the experiment, not deleted. There is deliberately no second
procedure here — otherwise it would be a duplicated decision ("one
capability").

**Contents of the record:** what was checked, what it was measured with,
version, volume, hardware, cold or warm run, raw numbers, conclusion. A
number without its measurement conditions is carried neither into the root
file nor into an ADR.
