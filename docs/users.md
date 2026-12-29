# 13. Users, sessions, channels · identity, RBAC

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

Moved out of the root rules file: the root keeps the rule names and a link
here. Checks, limits and tags are here; **what `[verified]`, `[inherited]`,
`[taken on faith]` mean and how they are promoted is in the root file's
header**. References like "section" and "appendix, item N" point there too,
as do the checklists and the non-compliance table.


The main part is for any project with people in it who have different
rights. The last subsection applies only if communication goes through a
messenger bot; otherwise it is deleted together with its heading.

**One identity, many channels.** `[taken on faith]`
`User` is a domain entity; a messenger account, a web session, an API key
are ways in. A rigid "user = external identifier" is forbidden: the second
channel will require moving the system off an identifier that has spread
across the tables. The binding is a table `identities (user_id, provider,
provider_user_id)` with uniqueness on `(provider, provider_user_id)`: one
external account belongs to one user.

**There are many users from day one, and a user has a role.**
`[taken on faith]` — except the check in the pass, which is `[inherited]`
("model and data"). Single-user mode is not a simplification but debt
bought back by rewriting every query. There are at least two roles, `admin`
and `user`:

- a role is an attribute in the database, not a list of identifiers in a
  config and not a comparison with a constant in code: a hard-coded admin
  cannot be revoked once the config has leaked;
- **the role check is in the pass** ("model and data"), next to ownership:
  there is nowhere to skip it;
- the default is the junior role; an admin is **appointed** (a milestone
  with the actor, "observability"); the first admin comes by migration or a
  deployment command, not "the first to log in";
- **admin is a right, not a different interface:** the same use cases, the
  same pass; a side route "for our own" is a second set of rules that will
  diverge from the first ("one capability");
- roles are extended by data, not by code: the use case asks "is right X
  granted", not "what is your role";
- an admin's actions over other people's data are a milestone with both
  identifiers: "who changed this" has an answer, especially when the answer
  is "we did".

**Multi-tenancy is in the schema, not added later.** `[taken on faith]` Every
table that holds users' data carries the owner from its first migration —
reference lists, system settings and the outbox do not; filtering goes through
the pass ("model and data"), not through the query author's memory. Outside, "no
such thing" and "not yours" are indistinguishable ("security"). The owner is a
user by default. If the brief's second round ("workflow") says the data belongs
to an organisation, the owner is the organisation, and a user reaches it through
a membership that carries the role inside it; the system-wide roles above stay
on the user and give no access to an organisation's data by themselves: that
takes a right granted by name, and using it is a milestone. The column is
`owner_id` either way; which of the two it names is an ADR written before the
first migration, because the kind of owner cannot be changed without rewriting
every query.

**Authorisation on every access, not at session login.** `[inherited]`
"Already logged in", "already said hello" is not an access state: every
incoming message goes through the pass as a separate request. A feature
removed from the interface is not protection: it can be reached directly.

**A dialogue session is state in the database** ("one capability"), keyed
by user and channel; otherwise a second instance or a restart resets
everyone mid-way. `[taken on faith]` *Applies if there is a conversational
channel — a bot, a chat, a multi-step form; otherwise delete it.*

- a dialogue step has an expiry: one abandoned a week ago starts over;
- a press on a button of an old message arrives into a foreign state and is
  politely rejected, not applied to the current one.

**Concurrent calls by one user double the state · the per-user queue.**
`[inherited]` Two quick presses must not run over each other: one user's runs of
the same command never overlap, so the second starts from the state the first
left. Whether the second is a repeat to be dropped is the idempotency key's
business ("transactions"). Concurrent calls by one owner — there the owner was a
user — doubled the state under load, and a queue per owner closed it (appendix,
item 9). The key is the logged-in user and the command, also where an
organisation owns the data: two members editing one record are an ordinary
concurrent edit, resolved in the use case, not here: ownership and fitness are
read again inside the transaction (`docs/events.md`), and the second one meets
the change of the first. Other commands of the same user, and deliveries to
subscribers (`docs/events.md`), are not held back; a command that a subscriber
runs for the user takes that command's lock. How it is built is
`[taken on faith]`:

- **one lock for both paths:** the command run in a request and the same command
  run as a job for that user take the same lock, outside the transaction — an
  advisory lock or one in the shared store ("one capability"). Its place in the
  pipeline is in `docs/events.md`; it is released after commit. A request that
  does not get it within its timeout answers "try again later" ("external
  contract"); a job that finds it taken waits without spending an attempt;
- **order is kept among jobs only:** a concurrency key or a group from the queue
  library, or, where it has none, the adapter hands a worker only the oldest
  unfinished job of that key, and nothing while that one is leased. A failing
  job holds back only later jobs of its own key, until it succeeds or goes to
  the dead-letter; reissued from there, it joins the end of the line. A request
  may overtake a waiting job: nothing here orders the two paths;
- **no lock is shared by everybody:** `anonymous` and a system actor stand for
  many callers, and a lock on them would put every login into one line. Such a
  call locks on its idempotency key if it carries one; repeated logins are held
  by the limits per account and per address ("security");
- **checked by:** item 11 of the port contract suite (`docs/events.md`) for
  jobs; for requests, tests: of two concurrent calls by one user, the second
  sees the state the first committed; a request and a job of one key do not
  overlap; two anonymous calls run in parallel.

**Flood is suppressed at the entrance, before the queue.** `[taken on faith]`
The rate limit **per user** sits before enqueuing: a hundred messages a second
from one user would pass both the pass and authentication, and per-user
serialisation would turn them into a long personal traffic jam paid for by
the shared workers. Whoever exceeds it gets a polite refusal, not a place in
the queue; the trigger is a milestone ("observability").

**Support is a role in the system, not access to the database.**
`[taken on faith]` An operator acts as themselves ("security"); "view as
the user" is an operation with a milestone ("observability"); blocking is an
operation with an actor and a reason. A human's reply in a dialogue is
marked as a human's reply.

### If the channel is a messenger bot (Telegram and the like)

`[taken on faith]` — the mechanics are documented by the vendor, not
verified by us. The section does not apply if there is no such channel.

- **trust the channel, not a field in the message:** the webhook is accepted
  only with a shared secret (`secret_token` and the
  `X-Telegram-Bot-Api-Secret-Token` header); a message without the right
  secret is dropped **before** the body is parsed; mini-app data is verified
  by signature on the server; the bot token is a secret ("configuration");
- **messages arrive repeatedly · at-least-once:** the message identifier
  (`update_id`) is the idempotency key ("transactions"); the webhook stores the
  job in the queue (`docs/events.md`) and only then replies 200, without waiting
  for the work, otherwise a long operation turns into a retry storm; if storing
  fails, it replies with an error and the channel sends the message again;
- **the channel's limits live in the adapter, not across the code:** rate
  limits, splitting long messages, escaping markup, retry after a refusal
  with the given wait (`retry_after`) — in one adapter behind a port. The use
  case says "reply to the user" and does not name an API method.

---
