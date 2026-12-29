---
paths:
  - "config/**"
  - "bootstrap/**"
  - ".env*"
  - "Dockerfile*"
  - "compose*.yml"
  - "docker-compose*.yml"
  - "infra/**"
---

# Configuration and secrets · 12-factor, fail fast

A name says that a rule exists, not what it asks for. Before a change that one
of these names touches, read that rule in `docs/configuration.md`. Here are
the names, so it is visible what exists:

- There are two kinds of settings, and they must not be confused
- Secrets come only from the environment or a secret store
- Application state is in the database, not on disk
- Configuration is validated at startup
- The default is safe
- A capability is born with a switch, otherwise turning it off costs a deploy
- Rebuilding ships untested bytes · one build, many environments
- Infrastructure is brought up by code, not by hand in a console
- The target machine is declared in numbers, and the check runs on it
