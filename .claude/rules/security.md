---
paths:
  - "config/**"
  - "src/**/Presentation/**"
  - "src/**/Infrastructure/**"
---

# Security · least privilege, secure by default

A name says that a rule exists, not what it asks for. Before a change that one
of these names touches, read that rule in `docs/security.md`. Here are the
names, so it is visible what exists:

- Least privilege
- An error is part of the contract
- Everything that comes from outside is untrusted
- Before sending anything out, a check that nothing forbidden leaves
- Sensitive data does not leave for the cloud through any door
- A check that fires on false positives is switched off on day one
- Output is escaped by context, not from memory
- A browser session is a cookie with flags, rotation and expiry
- A mutating request is protected from forgery
- A database leak is not a password leak
- Login cannot be brute-forced
- Security headers and CORS on every response, by test
- A user's file is its content, not its name
- An outgoing request to a user-supplied address does not reach the internal
  network
- A security event is a milestone before the investigation, not after
