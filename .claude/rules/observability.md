---
paths:
  - "bootstrap/**"
  - "src/Shared/**"
  - "src/**/Infrastructure/**"
---

# Observability · logging, notifications, health

A name says that a rule exists, not what it asks for. Before a change that one
of these names touches, read that rule in `docs/observability.md`. Here are
the names, so it is visible what exists:

- Cross-cutting facilities are laid down on day one
- Logging goes through the standard interface
- One log channel; behaviour by decorators · OCP
- Important milestones are logged without exception
- Notifications have one entry point, from day one
- Technical alerting hangs off the log, not written separately
- User notifications never go through the log
- The log has a growth limit and a retention period
- Metrics have a mandatory minimum and a limit on distinctions
- The chain does not break at a process boundary
- The observability store is a replaceable adapter and does not share the fate
  of what it observes
- Spend is a metric with a ceiling, not a bill at month end
- Health is a route, not a guess
