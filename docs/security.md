# 12. Security · least privilege, secure by default

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

Moved out of the root rules file: the root keeps the rule names and a link
here. Checks, limits and tags are here; **what `[verified]`, `[inherited]`,
`[taken on faith]` mean and how they are promoted is in the root file's
header**. References like "section" and "appendix, item N" point there too,
as do the checklists and the non-compliance table.


**Least privilege.** `[inherited]` Knowing an identifier grants no rights.
Beyond what was granted, a refusal **does not distinguish "no such thing"
from "not yours"** — otherwise enumerating identifiers reveals other
people's data. (Consequences for the schema are in "users", for response
codes in "external contract".)

**An error is part of the contract.** `[inherited]` An error's payload is
examined like a response: what it carries, who it goes to, what it reveals.
Leaks happen precisely in errors, and especially in those designed as help
for a human (appendix, item 8). A debug page with a stack trace and variables
is the same leak at full size: the application **does not start** with debug
on in production ("configuration", fail fast), and that is a configuration
test, not memory.

**Everything that comes from outside is untrusted**, `[inherited]` until it
is checked and converted to a type ("model and data"), at the boundary and
not deep inside a use case. Three shapes that pass typing and still bite:

- **fields by allow-list, not deny-list** (mass assignment): the boundary
  DTO enumerates what it accepts; an extra `is_admin` in the body is a 400,
  not silently into the entity. **Checked by:** a test with an extra field;
- **an OS command is an array of arguments, not a string;** concatenation
  into a shell is forbidden just like into SQL ("database"). **Checked by:**
  a linter on shell invocations built as a string (`docs/stacks.md`);
- **a path is an identifier, not a path:** a user-supplied file name is looked
  up in a registry, not substituted into the file system (traversal).
  **Checked by:** a test with `../` in the name → 400.

**Before sending anything out, a check that nothing forbidden leaves.**
`[inherited]` The pre-push hook looks **only at the added lines**: keys,
tokens, passwords, home paths. What was sent cannot be recalled: a commit can
be deleted, an indexed copy cannot, so the check sits before the push.

**Sensitive data does not leave for the cloud through any door.**
`[taken on faith]` A secret is revoked in a minute, personal data never, and
the damage from it is someone else's, not ours. Forbidden on a par with keys:
production dumps and their fragments, personal data in fixtures and tests,
production logs, screenshots with other people's records. There are more
doors than the push: a task description, a comment, an attachment, a build
artifact, an error text in the tracker — the hook closes the first, the rest
are closed by the rule "production data does not leave the production
perimeter". Outward goes only synthetic or anonymised data; anonymisation is
a capability with one entry point ("one capability"), not a manual
replacement before sending. A private repository does not count as
protection: it changes with one switch, and mirrors, forks and build systems
already have a copy. **Limit:** this is about data leaving the product's own
flow — into a repository, a tracker, a tool, a model. A processor the
product needs in order to work — mail, payments, an observability store —
receives what its job requires, and an ADR names what is sent.

**A check that fires on false positives is switched off on day one**
`[taken on faith]` and becomes worse than none: sample values go into
exceptions; a bypass carries a reason that lands in the output, not a silent
"skip checks" flag.


## Web application

The rules above come from projects without a browser client; there is no browser
in them. Below is what a web application would otherwise get wrong in its first
week. The codes in brackets are OWASP Top 10 (2021) categories, so an auditor
can find the rule, not so we can report: **OWASP is a source of checks, not of
rules**, and a table "A01…A10 → ✓" in the document would be a ritual that goes
green with no protection.

**Output is escaped by context, not from memory.** `[taken on faith]` (A03)
A user's string inserted into a page as is becomes someone else's script for
everyone who opens it. Escaping is on by default in the template engine and
distinguishes context: HTML, attribute, URL, JavaScript; raw output is an
explicit construct in an allow-list of places with a reason. JSON leaves as
`application/json`, not as `text/html`. **Checked by:** a test renders
`<script>` in every template context and checks it is escaped; a linter —
raw output only from the allow-list. **Limit:** an SPA — the same thing with
a linter on `dangerouslySetInnerHTML` and `v-html`.

**A browser session is a cookie with flags, rotation and expiry.**
`[taken on faith]` (A07) A cookie without `HttpOnly` is read by a script,
without `Secure` by the network, without `SameSite` by another site; a session
that did not change its identifier at login is fixation: the attacker handed the
victim their identifier in advance. Hence three flags, the identifier changes at
login and on role change, the session has two expiries — idle and absolute, and
logout kills the session on the server (state in the database, "one
capability"), not just the cookie. **Checked by:** a test on `Set-Cookie` — all
three flags; a test — the identifier before and after login differ; a test —
after logout the old identifier is rejected; a test — a role change gives a new
identifier; two tests with the clock moved — the idle and the absolute expiry
each end the session. **Limit:** a machine client uses a bearer token in a
header, not a cookie; a token in `localStorage` is forbidden by a linter — any
script on the page can read it.

**A mutating request is protected from forgery.** `[taken on faith]` (CSRF) The
browser sends the cookie on its own, and a foreign page with a `POST` form to
our address performs an action on behalf of the logged-in user. Mutating
requests carry a token (from the framework); `SameSite` is the second line, not
the first; `GET` does not change state. **Checked by:** a test — `POST` without
a token → 403; a linter — `GET` handlers contain no call to a mutating use
case. **Trigger condition:** the first endpoint authenticated by a cookie; a
pure bearer API without cookies does not need this protection.

**A database leak is not a password leak.** `[taken on faith]` (A02) Passwords
get reused, and a leaked unsalted or fast hash (MD5, SHA-1) opens other
people's accounts in other systems. The hash is argon2id or bcrypt from the
framework, with its default parameters; no home-made cryptography; comparison
is constant-time; a password reset is a one-time short-lived token that is
sent, not shown; the password does not reach the log or an error message —
masking is in the logger adapter, with a test ("observability"). **Checked
by:** a test on the hash prefix in storage (`$argon2id$`, `$2y$` or `$2b$`); a
test — a reset token used a second time is rejected. **Trigger condition:** the
first password login; a project on an external identity provider only does
without it.

**Login cannot be brute-forced.** `[taken on faith]` (A07) Without an attempt
limit, passwords get guessed and leaked credential pairs get replayed against
our login (credential stuffing). The limit is per account and per address, with
growing delay and 429; the response to "no such user" and "wrong password" is
the same, in timing too — a consequence of "least privilege" above. **Checked
by:** a test — N failures → 429; a test — the texts and codes of the two
refusals match, and the password check runs, at the same cost, for an account
that does not exist. That catches an early exit; equal time to the millisecond
is not promised and not tested. **The trigger condition** for a second factor is
granting the right to act over other people's data ("users"), the first
administrator included; before it, it is friction with nothing to protect.

**Security headers and CORS on every response, by test.** `[taken on faith]`
(A05) Without `frame-ancestors` the page gets put in someone else's `iframe` and
clicks get hijacked; without HSTS the first visit goes over HTTP; CORS with `*`
and credentials hands data to any origin. Headers are set by one HTTP middleware
at the edge, before routing — so a response that never reaches a handler carries
them too: HSTS, `X-Content-Type-Options: nosniff`, `Content-Security-Policy`
with `frame-ancestors`, `Referrer-Policy`; CORS is an explicit list of origins.
**Checked by:** an integration test on any response — the headers are there; a
test — a foreign origin does not get `Access-Control-Allow-Credentials`.
**Limit:** CSP starts as `report-only`, tightened by reports rather than by
faith, and is enforced before the first deploy, once the acceptance tests pass
on staging with it enforced: a strict policy on day one breaks inline scripts
and gets switched off for good ("a check that fires on false positives").

**A user's file is its content, not its name.** `[taken on faith]` (A08) An
executable named `.png` served from our domain is foreign code on our users'
machines; an upload without a limit is a full disk. The type is by content
signature and an allow-list, not by extension and not by the client's header;
the size limit fires **before** the body is read when the declared length is
over it (413), and otherwise the bytes are counted while reading and the first
one over the limit ends it; storage is under a generated name in object storage
("configuration"), not in the service's directory; serving is with
`Content-Disposition` and `nosniff`, images are re-encoded. **Checked by:** a
test — an `.exe` named `.png` is rejected; a test — a body over the limit, with
a declared length and without one, is rejected without being read in full.
**Trigger condition:** the first upload.

**An outgoing request to a user-supplied address does not reach the
internal network.** `[taken on faith]` (A10) A URL from a form that our
server opens itself (a webhook, an avatar by link, an import) reaches cloud
metadata and internal services that are closed from outside. The address is
resolved and checked **after** resolution: private ranges, `localhost`,
link-local are rejected; redirects there are not followed; a timeout and a
response size limit are named. **Checked by:** a test — `169.254.169.254`,
`10.0.0.1`, `localhost` and a name resolving to them are rejected; a test —
a redirect to an internal address is not followed. **Trigger condition:** the
first user-supplied URL.

**A security event is a milestone before the investigation, not after.**
`[taken on faith]` (A09) A breach without milestones is seen a month later from
someone else's email. Failed and successful login, authorisation refusal, role
change, password reset, an admin's action over other people's data ("users") —
milestones with the actor, the address and the outcome, in a destination of
their own with a named retention period ("observability"); a spike in refusals
is an alert. **Checked by:** a test — every event in the list writes a
milestone; a test — the spike threshold fires on a fake.


## Where the rules end

- **the whole "web application" set — from the first browser client;** an
  API without a browser takes passwords, brute force, headers, uploads,
  SSRF and milestones, but not escaping, cookies and CSRF;
- **DAST** (a scanner like ZAP baseline in CI) — **trigger condition:** the
  first public address; before it there is nothing to scan;
- **ASVS level 1** is a source of questions for the revision
  ("documentation"), not the document's checklist: a rule appears here only
  with a named damage and a check, not because it is in the list.

---
