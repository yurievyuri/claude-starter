---
paths:
  - "src/**/Domain/**"
  - "src/**/Application/**"
  - "src/**/Presentation/**"
  - "migrations/**"
---

# Model and data at the boundary · DDD, DTO, validation

A name says that a rule exists, not what it asks for. Before a change that one
of these names touches, read that rule in `docs/model.md`. Here are the names,
so it is visible what exists:

- An invalid state must be inexpressible
- An entity and a value are equal in different ways, and the mix-up is not
  visible at once
- A shared value lives under a name in one place, not as a literal across the
  code
- A singular baked into the schema is bought back by a rewrite
- A pass: one entry check instead of copies per use case
- What is shared must be the list of mandatory checks, not just the types
- Data crosses a boundary as a DTO, not as an array
- Validation is one library and one layer, not checks across the code
- Two names for one thing become two things in the code · Ubiquitous Language
