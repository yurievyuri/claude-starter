# 16. Documentation

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

The names of these rules are in `.claude/rules/documentation.md`: Claude Code
loads that list when it opens such code. What the tags `[verified]`,
`[inherited]` and `[taken on faith]` mean is in `docs/rules.md`. A section
named in quotes is found by the map in the root file; "appendix, item N" is in
`docs/origins.md`.

**A contract does not count as changed until the document is changed.**
`[taken on faith]` A route, a field, a response code, a limit are not done until
the specification describes them exactly. Held by a check: a test compares
routes, fields with their types and requiredness, response codes and limits with
the specification **in both directions**, a difference fails the build, and the
check itself is checked by a fake. A document a day behind lies for a whole day
— long enough for someone to write a client against it.

**Every document has one job, visible from its name.** `[inherited]` — the
principle; `[taken on faith]` — the contents of the table. The rules ship
the root, the lists, the files whose question is a section of the rules, events,
`rules`, `checklists`, `origins`, `non-compliance`, the verification digest, the
cold-review set, the practices, the stacks and the debt register; the others are
the project's own and appear when their "grows with" event first happens.

| file | question | grows with |
|---|---|---|
| the root rules file | what every session needs, and the map of the rest | a rule that keeps being broken |
| `.claude/rules/*.md` | which rules exist for the code being opened | a rule added, renamed or deleted |
| `README.md` | how to bring the project up, run its tests, where to look next | a change of either command |
| `docs/rules.md` | how a rule is written, tagged, found and deleted | a change of that procedure |
| `docs/checklists.md` | what must be ready before the next stage | a rule that needs a stage |
| `docs/origins.md` | which incidents the inherited rules come from | an incident brought from another project |
| `docs/non-compliance.md` | which rules are knowingly not met | every such decision |
| `docs/language.md` | the rules of the "language" section | a rule edit |
| `docs/architecture-rules.md` | the rules of the "architecture" section | a rule edit |
| `docs/one-capability.md` | the rules of the "one capability" section | a rule edit |
| `docs/model.md` | the rules of the "model and data" section | a rule edit |
| `docs/transactions.md` | the rules of the "transactions" section | a rule edit |
| `docs/oop.md` | the rules of the "OOP" section | a rule edit |
| `docs/documentation.md` | the rules of the "documentation" section and this table | a rule edit |
| `docs/structure.md` | where things are ("one capability") | a new kind of file |
| `docs/capabilities.md` | where this is done ("one capability") | a new capability |
| `docs/architecture.md` | how it is built, what exists | a change of composition |
| `docs/adr/NNNN-*.md` | why we decided so | every decision |
| `docs/prior-art.md` | what already exists in the open; what we looked at and why we did not take it | before a new capability |
| API specification | the external contract ("external contract") | a contract change |
| `CHANGELOG.md` | what changed for the user, by version ("workflow") | every change a user will notice |
| `docs/findings.md` | what happened **in this project**, by date: keeper and calendar, incidents, deletions, revisions, experiments | every such event |
| `docs/field-report-*.md` | what a live incident showed about a rule, told without private data; where it was sent | an incident that concerns a rule |
| `docs/brief-*.md` | what exactly we are building and what we do not know yet ("workflow") | when "workflow" asks for one |
| `docs/plan-*.md` | in what order we build, when a part is closed and where the work stands now ("workflow") | when "workflow" asks for one |
| `docs/cold-review.md` | how to run a cold review ("documentation") | a procedure edit |
| `docs/cold-review-handoff.md` | the text handed to the cold reader | a procedure edit |
| `docs/cold-review-log.md` | what the cold reviews found ("documentation") | every review |
| `docs/database.md` | the rules of the "database" section | a rule edit |
| `docs/observability.md` | the rules of the "observability" section | a rule edit |
| `docs/presentation.md` | the rules of the "output" section | a rule edit |
| `docs/configuration.md` | the rules of the "configuration" section | a rule edit |
| `docs/security.md` | the rules of the "security" section | a rule edit |
| `docs/users.md` | the rules of the "users" section | a rule edit |
| `docs/api-contract.md` | the rules of the "external contract" section | a rule edit |
| `docs/workflow.md` | the rules of the "workflow" section | a rule edit |
| `docs/tests.md` | the rules of the "tests" section | a rule edit |
| `docs/ready-made.md` | the rules of the "DRY, YAGNI and ready-made solutions" section | a rule edit |
| `docs/stacks.md` | which tool performs each named check, per stack | a new stack or tool |
| `docs/events.md` | the rules for events and jobs: dispatcher, queue, port contract | a rule edit |
| `docs/events-catalog.md` | which facts exist and who depends on them; generated by `events:list`, checked in CI | every event |
| `docs/practices.md` | the executor's working practices: probes, tools, reports | every paid-for lesson |
| `docs/verification-without-ritual.md` | a one-page digest of the verification rules ("tests", "workflow", `docs/practices.md`), to hand out on its own | an edit of those rules |
| `docs/debt.md` | what was deferred deliberately: price and trigger condition ("debt") | every deferred decision |
| `docs/runbook.md` | what to do when it breaks | the first deploy, then every outage |
| `docs/measurements.md` | how to run an experiment on the environment's behaviour ("measurements") | a new kind of experiment |

**Clarity is checked by a reader without history, not by rereading.**
`[taken on faith]` The author cannot read the rules for the first time: they fill in
the gaps silently, so their rereading confirms what they understood, and what
breaks is what they did not. A cold review runs on a version considered ready,
on request or on the keeper's calendar, instead of rereading; the input is
artifacts only; the procedure and the kinds of findings are in
`docs/cold-review.md`. The reviewer has nothing to judge the rules' correctness
with — they report what cannot be acted on from the text alone. **The result is
a number:** how many times they would have had to ask the author; it grows from
review to review — the document is drifting into "clear to those who were
there". One reader is cold once — spend them on a version you consider ready.
**Checked by:** an entry in `docs/cold-review-log.md`; an edit from a finding
links to it.

**Decisions go in ADRs.** `[taken on faith]` Context, options, choice,
consequences. What is refuted is marked, not deleted — together with a note
on what was wrong with the experiment.

**A new checkout cannot be started or tested · the README.** `[taken on faith]`
It answers three questions: how to bring it up, how to run the tests, where to
look next. **Checked by:** CI runs its first two answers ("one capability").

**The document has a calendar revision, and it has a name on it.**
`[taken on faith]` Every other mechanism here fires on an event — an outage,
an argument, a weight threshold. While there are no events, nobody rereads
the document, and "the table has not changed for months" has nobody to
notice it: observation without an observer is not observation. So the
revision happens **at least once a quarter** — a deploy is a good moment for
it, not a condition — and it has **one keeper, named by name** — not "the team": a
document everyone maintains is maintained by no one. The keeper does not
decide alone; they are obliged to run the pass and bring out the findings.

The keeper also runs **the project's whole calendar** — otherwise the
periodic obligations scattered across the rules are done by no one: the
restore-from-backup check ("database"), the contract run against the
third-party API ("architecture"), dependency updates ("DRY, YAGNI and
ready-made solutions"), the cold review ("documentation") and the revision
itself. Until the project names its own intervals: the restore check and
the revision quarterly, the contract run weekly, minor dependency updates
monthly, a cold review on every version considered ready and at least twice
a year. The list is at the top of `docs/findings.md`, under the keeper's
name; a missed date is a finding, not forgetfulness.

The pass goes by a list, not by "rereading":

1. **tags:** what became `[verified]` since last time; what has stayed
   `[taken on faith]` for the third revision in a row (each entry names the
   rules it examined here; the count is read from the entries) — give it a
   check, or delete it if nobody can name the damage any more; one that has both
   stays, on faith;
2. **the non-compliance table and `docs/debt.md`:** have the conditions
   fired; are there known violations not recorded there — direct pushes
   that carried product code among them ("workflow"); rows without a price
   or a condition, and exceptions of the dependency scan past their date,
   are removed;
3. **uncheckable rules against today's tools:** the stack is chosen, the
   linters exist — which rule can now be assigned a check;
4. **dead rules:** whose damage is no longer possible ("origin tags") — delete
   the text, the name in the list and the line in the root;
5. **weight and drift:** the size of the root against the threshold, the
   number of questions in the last cold review; the incidents without a field
   report.

- **limit:** the revision is not a review of the whole file; a pass over the
  five items, an hour, the result is edits and an entry in
  `docs/findings.md` with the date and the outcome per item. A review with
  no findings three times in a row — a fake gets planted ("workflow");
- **checked by:** a revision entry with a date; its absence for a period is
  in itself a finding of the next revision.

**The road runs both ways:** a line of the root that needs an explanation gets
it in `docs/`, not in the root; a conclusion from `docs/findings.md` that cost
time becomes a line in the rule it changes — otherwise it will be discovered
again in a year. The tag becomes `[verified]` only if the entry is an incident
("origin tags").

**A lesson that stays in one project is paid for again in the next · the field
report.** `[taken on faith]` An incident on a live project is the only thing that
shows whether a rule holds, and the starter does not see it. So an entry in
"Incidents" that concerns a rule becomes a report to the source named at the top
of `CLAUDE.md`: the rule held, failed, was refuted or was missing. The
`field-report` skill drafts it when a part is closed and at the revision;
`docs/field-report-*.md` keeps the text and the address of the issue.

- **Only what live work has shown.** The incident happened to a product with
  users, after the rules came into the project, and a new wording has gone out
  with at least one release. An idea, or an incident on a trial copy, is not a
  report.
- **Nothing leaves by itself.** The page it goes to is public. The report tells
  the shape of the failure, without names, code and log lines; the owner reads it
  and sends it, and "Field reports: on" or "off" at the top of `docs/findings.md`
  is the owner's too.
- **Checked by:** `scripts/field-report.py` refuses a report without a dated
  incident, a live project, an existing rule name or a release with the new
  wording, and one that holds an address, a key or the project's name; with
  `--pending` it names the incidents without a report, and the revision reads
  that list. Clients' names it does not know: the owner's reading is the check.
- **Trigger condition:** the first incident after the first user. **Limit:** a
  project that may not speak about itself writes "off", and the rule is silent.
