---
paths:
  - "src/**"
  - "bootstrap/**"
---

# Architecture · Clean Architecture, Hexagonal, DIP

A name says that a rule exists, not what it asks for. Before a change that one
of these names touches, read that rule in `docs/architecture-rules.md`. Here
are the names, so it is visible what exists:

- A module boundary is held by a check, not by an agreement
- Use cases take ports, not implementations · DIP
- Every load-bearing node is attached through an interface · Ports & Adapters,
  ACL
- A load-bearing third-party service is a co-owner of the system, not a detail
- A port per capability, not per component · ISP
- Safe behaviour is the default, not a manual assembly
- The second of a kind is a test of the frame, not a feature
