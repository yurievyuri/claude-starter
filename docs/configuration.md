# 11. Configuration and secrets · 12-factor, fail fast

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

Moved out of the root rules file: the root keeps the rule names and a link
here. Checks, limits and tags are here; **what `[verified]`, `[inherited]`,
`[taken on faith]` mean and how they are promoted is in the root file's
header**. References like "section" and "appendix, item N" point there too,
as do the checklists and the non-compliance table.


**There are two kinds of settings, and they must not be confused.**
`[taken on faith]`

| | **bootstrap** | **application** |
|---|---|---|
| where | environment / `config/*.yaml` | **the database** |
| what | DB and external system addresses, port, environment mode | user options, tariffs, limits, flags, schedules, content ("language") |
| change | at deploy | during operation |
| by whom | an engineer | a user, an administrator |

The boundary: **is it needed for the application to start and reach the
database, or is it the address of an external system?** Yes — environment/YAML;
no — the database.

**Secrets come only from the environment or a secret store.** `[inherited]`
Configuration files in the repository hold no secrets; a file with secrets
is never committed; the repository holds only a sample with the set of
fields. Secrets are not written to the log and do not get into error
messages.

**Application state is in the database, not on disk.** `[taken on faith]`
A file next to the service does not survive a second instance ("one
capability"), does not get into the backup ("database"), has neither
history nor author:

- default values are in code: an empty settings table gives a system that
  starts and answers, with every setting at its default and every new
  capability off (below);
- access goes through a typed `Settings` port ("one capability"), not a
  query from a use case;
- reads are cached in an external cache or with a short TTL ("one capability"):
  invalidation on write reaches only its own instance, the others live until the
  TTL expires; an unbounded local cache is that very state in the process. The
  TTL is a stated number: it is how long a switch takes to act;
- a settings change is a milestone with the actor ("observability"): "who
  switched the check off" has an answer;
- uploads and reports go to object storage behind a port, not the service's
  directory.

**Configuration is validated at startup.** `[taken on faith]` Parsed into a
typed object at launch; a missing required field fails the service at once,
not on the consumer's first request.

**The default is safe.** `[inherited]` An unset flag means the stricter
behaviour. Debug modes are never turned on in production, as a matter of
principle.

**A capability is born with a switch, otherwise turning it off costs a
deploy.** `[taken on faith]` A feature grown into the code without a toggle,
on the day it does harm — a bug, load, abuse, a legal demand — is turned off
by a rollback or by surgery; in the middle of an outage that is the
difference between a minute and an hour. Every new product feature ("one
capability") carries a flag in the application settings from day one —
through the `Settings` port, that is, acting without a deploy; the switch is
the minimum, the other controls of the capability live there too, not in the
code:

- **switching off is complete:** the capability's code does not execute. A
  hidden button is not switching off: the capability can be reached directly
  ("users"). Its jobs that have not started stay in the queue without spending
  attempts and check that the work is still needed when it is on again. What has
  already been sent to an external system is not recalled, and settling it —
  reconciliation, an attempt without an answer (`docs/events.md`) — goes on
  while the feature is off;
- **the flag is checked at the capability's entry point**, the third step of the
  pipeline (`docs/events.md`), not by `if`s across the code: a flag checked in
  fifteen places will be skipped in the sixteenth — the same damage as a
  protection that can be left unwired ("architecture");
- **switched off is an honest state:** a clear "unavailable" ("output"), not
  an error; the capability's data survives switching off — off ≠ deleted;
- **the default is off:** a new capability is turned on explicitly (the rule
  above);
- **checked by:** the "flag off" case is a mandatory test of the capability, run
  through every entry use case on its line in the registry: the system is alive,
  the capability is honestly unavailable, the toggle acts without a deploy or a
  restart.

**Rebuilding ships untested bytes · one build, many environments.**
`[taken on faith]` The artifact is not rebuilt per environment; the only
difference is configuration. **Checked by:** the deploy to production takes the
artifact by the digest that passed staging, and refuses any other.

**Infrastructure is brought up by code, not by hand in a console.**
`[taken on faith]` *Applies if the project is deployed anywhere — a cloud,
a managed service or a server of your own; delete it only for a library or
a tool that is never deployed.* What was clicked together in a console or
typed into a server by hand is not
reproducible, not reviewable and lives in the clicker's head — the same as
files spread across the system ("one capability"), only more expensive: the
second environment is assembled by hand and silently differs from the
first. The environment description is in the repository, applied by a
command, and changes go through the usual review; a manual edit of the
production environment is an incident, not a practice, and the description
is brought in line afterwards. The environment state is shared and
protected, not on someone's laptop.

**The target machine is declared in numbers, and the check runs on it.**
`[taken on faith]` Hardware found out after design is found out by failure:
a solution sized for memory that is not there gets rewritten whole, not
tuned. Ceilings — memory, cores, disk, network — are written in an ADR next
to the load numbers ("external contract") and set as container limits
rather than left at "whatever they give": with an explicit limit, exceeding
it fails predictably; with an implicit one the system picks the victim
itself, and it turns out not to be the culprit.

- **the developer's machine is not the reference:** a warm cache, a fast
  disk, many cores — a measurement on it answers about it ("measurements").
  The performance test ("tests") runs on an environment comparable to the
  target;
- **the ceiling chooses the architecture, not the other way round:** what
  does not fit in memory goes behind a port — an external cache, storage, a
  queue ("architecture"); what fits is done more simply. The choice and its
  numbers go in an ADR;
- **resource exhaustion is an ordinary use case, not an outage:** the disk
  ran out, memory approached its limit, the network went away — degradation
  and a clear refusal ("output"), a metric and an alert ("observability"),
  but not silent data corruption;
- **limit:** an order-of-magnitude estimate, not tuning to a CPU model; the
  target environment changed — the numbers are reread, like any assumption;
- **checked by:** a run in a container with the declared limits — exceeding
  them fails rather than slowing down unnoticed.

---
