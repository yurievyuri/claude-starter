# 10. Tests · TDD, choice of kind by risk, mutation testing

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

Moved out of the root rules file: the root keeps the rule names and a link
here. Checks, limits and tags are here; **what `[verified]`, `[inherited]`,
`[taken on faith]` mean and how they are promoted is in the root file's
header**. References like "section" and "appendix, item N" point there too,
as do the checklists and the non-compliance table.


**Red before green, and the red must be seen.** `[inherited]`
A test is written before the code and must fail before the code appears: a
test that never failed may have replicated the mistake of existing behaviour.
This rule is the first to be broken, and silently — so the rhythm is
checked, not felt: for each closed part the plan file keeps the new tests'
failures from before the code ("workflow"), a defect fix quotes its own in
the merge request, and the reviewer reads them as the first question. A
separate red commit is allowed on the capability's branch, not required;
the main branch stays green.

**The kind of test is chosen by risk, not by ritual.** `[taken on faith]`
A test written for ritual gives a green tick without removing a single risk
— and costs as much as a real one: run time and an edit at every change. The
document's gates (red before green, closing a part, mutations) answer "when"
and "how strictly" but not "which kind": the kind is chosen for the part's
risk, proposed in the brief ("workflow") and written into the plan with the
answer "which risk it removes" — the plan review catches both a superfluous
ritual and a missing kind when its condition has fired ("workflow"). The
project's palette and when a kind becomes mandatory:

| kind | what it removes | mandatory from |
|---|---|---|
| unit | the logic of a part | the first part (the "red unit" cycle) |
| integration | seams with the real DBMS and nodes | the first capability ("database") |
| e2e / acceptance | the capability as a whole | the first capability (levels below) |
| mutation | the quality of the tests themselves | the first closed part (below) |
| contract | the stub and the adapter do not diverge | the first port with a stub (below) |
| regression | what was fixed does not come back | the first defect ("workflow") |
| smoke | the deploy is alive: health + the key use case | the first deploy |
| property-based | an invariant over a class of inputs, not an example | the first parser, serialisation or VO with a reversible invariant |
| security | "not yours" is indistinguishable from "no such thing"; the pass cannot be bypassed | the first capability with a resource ("security") |
| performance | the declared limits hold; N+1 | the first declared limit ("external contract"); N+1 from the first list query ("database") |
| chaos / resilience | an instance crash and a node outage are survived | the second instance in production or the first load-bearing external node |

A test is code too: one that removes no risk — mutations do not notice it, it
fixes no contract — is deleted like any code without a caller ("DRY, YAGNI
and ready-made solutions").

**Levels are written outside-in; mutations are run, not written.**
`[taken on faith]` First the outer test on the whole capability — it turns
red first and stays red all through the work **on its own branch** (the
shared build is protected by green CI at merge, "workflow"); inside it, the
cycle "red unit → code → green". Mutations are not written but **run** — on
the finished tests and code; their place is the closing of a part (on the
changed files) and the merge (a full run in CI). Expensive gates go on a
completed part, not on every step: a run after every edit turns minutes into
hours (appendix, item 16).

**A part is closed before moving to the next.** `[taken on faith]` A part is one
item of the plan's order, with its own closing criterion ("workflow"). Closed:
that criterion holds, the units are green, the part has been run live (the rule
below), mutations have run, survivors are killed or recorded with a reason; the
capability's outer test turns green with the last part. Two half-checked parts
cost more than two closed one after another: at the first failure nobody knows
whose half it is. Signs of violation: "I'll finish the tests later"; red next to
another part's new code; an edit on top of mutations that were never run. The
rule is per executor: two of them hold two parts, one each, in separate branches
("workflow").

**Green gates do not replace a live run.** `[inherited]` All the production
defects of a two-day ticket were found by hand — a screenshot, a real action,
state through a debug API — after five rounds of review and one hundred percent
mutation: mutation checks the quality of the tests, not the correctness of the
product, and is not an oracle of correctness. So closing a part includes running
the capability live, through its own channel; a part closed before the channel
exists is run through its real entry point, and the report says that the channel
was not exercised. Per-function tests are silent about a missed condition
between surfaces — for a capability with several surfaces the plan carries a
table "surface × application state": what can be shown where; that is exactly
the class it catches (appendix, item 17).

**Tests are checked by mutation, not by coverage.** `[inherited]`
A surviving mutant is an unpinned **decision**, not an uncovered line.
Principles independent of the tool:

- **a vanished mutant is more dangerous than a survivor:** a survivor is visible
  in the report, a vanished one silently shrinks the check while the final score
  looks excellent (appendix, item 7). **Checked by** (`[taken on faith]`): CI
  compares the list of mutants with the previous run by the tool's own
  identifiers; where it has none, by count per file. One gone without a change
  in its code fails; equal counts do not show that one mutant was replaced by
  another;
- "did not apply" is read on a par with the score;
- a process crash counts as failed tests, not as "did not build";
- **the check is checked by a fake:** a known-bad input must fail the run —
  this applies to the configuration of a ready-made mutation tool as well
  (`docs/stacks.md`).

**Stubs for logic, the live system for assumptions.** `[inherited]`
A stub knows our expectations; the system does not. A divergence between the
stub and the adapter hides a defect — the contract suite is shared by both
implementations of the port. The same thing holds LSP: semantics not written
into the port will turn out different in the second implementation, and they
will diverge silently.

**A concurrency test is checked by breaking it.** `[inherited]` Remove the
protection — the test must fail, and fail rather than hang: check completion
order, do not race against time.

**"No tests here" applies to an experiment, not to a rule.** `[inherited]`
A rule that moved into uncoverable code (a spike, a script, a migration)
leaves the check silently.

**A test is no place for randomness.** `[taken on faith]` Time, randomness,
identifiers — through a port ("architecture"), pinned in tests; a shuffled order
or a generated example is random by a seed that the report prints and the next
run can repeat. A flaky test is fixed; it is deleted only when another test pins
the same decision.

---
