# 1. Architecture · Clean Architecture, Hexagonal, DIP

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

The names of these rules are in `.claude/rules/architecture.md`: Claude Code
loads that list when it opens such code. What the tags `[verified]`,
`[inherited]` and `[taken on faith]` mean is in `docs/rules.md`. A section
named in quotes is found by the map in the root file; "appendix, item N" is in
`docs/origins.md`.

**A module boundary is held by a check, not by an agreement.** `[inherited]`
Dependencies point inward only, and a violation **fails the work before
merge**: the compiler if the language is compiled, otherwise an architecture
linter in CI (`docs/stacks.md`). The domain does not see the framework, the
DB, HTTP, the platform SDK. An agreement holds exactly until the first "it'll
be faster to go direct here".

**Use cases take ports, not implementations · DIP.** `[inherited]`
Infrastructure does not create domain policies — otherwise one rule ends up in
three places.

**Every load-bearing node is attached through an interface · Ports & Adapters,
ACL.** `[inherited]` A load-bearing node is one whose failure stops a product
feature. Database, cache, queue, payment gateway, mail, file storage, search,
LLM, clock, identifier generator — ports; the concrete PostgreSQL/Redis/Stripe —
replaceable adapters. It is not only the vendor that changes: a major SDK
version, a tariff, an "in-memory for tests" mode.

- **the interface describes our need, not the shape of someone's SDK**;
  foreign types, codes and exceptions stay outside the boundary;
- **two implementations are proof, one is intent** (see "The second of a
  kind" below);
- **semantics are fixed by a shared contract suite** for all implementations
  ("tests");
- **switching is done by configuration in the Composition Root**; two versions
  of a node are one more adapter-decorator, not a branch in the logic;
- **do not abstract everything · YAGNI:** a port goes where the node is
  external, replaceable or in the way of tests.

**A load-bearing third-party service is a co-owner of the system, not a
detail.** `[taken on faith]` *Applies if a capability stands on someone else's
API; otherwise delete it.* The port and the anti-corruption layer (above)
cover the shape of the foreign node, but not its will: their contract changes
without us, our quota is shared with them, and access can be shut.

- **their version is pinned, their changes are tracked:** deprecation notices
  are read by the keeper ("documentation"), not "we'll find out when it
  falls over";
- **the contract is checked at the source, not at the stub:** the same port
  contract suite ("tests") gets a third run, after the stub and our adapter —
  against their sandbox, on a schedule rather than on every merge; without a
  sandbox, against the live API, but only the operations that leave nothing
  irreversible behind — a charge or a sent message cannot be cleaned up — and
  the report names the rest as unverified; otherwise the drift is found by
  users, while our green tests confirm our own fiction about their behaviour;
- **their limits become ours:** rate limits are derived from their quota
  ("users"), otherwise the quota runs out for everyone at once; their "too
  often" error is an ordinary use case with a wait, not an outage;
- **the price of leaving is named before entering:** what we do if the
  service, tariff or account disappears, and how we take our data out. The
  port makes replacement possible, not free; the estimate goes in an ADR.

**A port per capability, not per component · ISP.** `[inherited]`
The sign of a violation: an implementation writes a stub for a method nobody
will call on it. A "read-only" port is a meaningful thing.

**Safe behaviour is the default, not a manual assembly.** `[inherited]` If a
protection can be left unwired, one day it will be. The Composition Root — the
one place where the object graph is assembled — exposes operations, not use
cases: in this rule an operation is a use case already wrapped in its
protections, and the bare one is not reachable from outside. The unsafe path is
inexpressible. **Checked by** (`[taken on faith]`): a test calls every exposed
operation with valid input as an actor without rights, and each answers with the
refusal of access — a validation error does not count — except those granted to
`anonymous` by name. *Reread at every new USE CASE, not at every new
implementation of a mechanism* (appendix, item 1).

**The second of a kind is a test of the frame, not a feature.** `[inherited]` A
generalisation from one example is not a generalisation. If adding the second
implementation or the second module required editing the core, the
generalisation failed, and that is a **result**, not a failure: the core is
reworked now, while there are two, and the decision goes in an ADR.
