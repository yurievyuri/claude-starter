# Tools by stack

*Author — [yurev.uk](https://yurev.uk), [codelot.uk](https://codelot.uk) · Telegram [@yurievyuri](https://t.me/yurievyuri).*

The rules name a check; this table names the tool that performs it in each
stack. It holds no rules of its own. **Keep every column you use, one per
language of the project, and delete the others**; a stack that is not here adds
a column, not a sentence in nine places. An empty cell is a statement, not a
gap: no stock tool was found, and the check is a review question until someone
writes a custom linter rule; writing one is not a precondition for starting —
except a check that a checklist stage names: that one is a script of our own,
written by that stage.

| check (rule, section) | PHP | TypeScript | Python | Rust |
|---|---|---|---|---|
| module boundaries ("architecture") | `deptrac` | `eslint-plugin-boundaries` | `import-linter` | crate boundaries and `pub(crate)` — the compiler |
| validation at the boundary ("model and data") | Symfony Validator | Zod | pydantic | `validator` crate |
| ORM behind the repository ("database") | Doctrine, Eloquent | Prisma | SQLAlchemy | Diesel, SeaORM |
| logger interface ("observability") | PSR-3 `LoggerInterface` | our own `Logger` interface — the platform has no standard one | stdlib `logging` | `log` facade or `tracing` |
| direct printing — the calls a linter rule bans ("observability") | `echo`, `print`, `var_dump` | `console.log` | `print` | `println!`, `dbg!` |
| mutation testing ("tests") | Infection | Stryker | mutmut | `cargo-mutants` |
| magic literals ("model and data") | `phpmnd` | `no-magic-numbers` (ESLint) | `PLR2004` (ruff) | — |
| shell command built as a string ("security") | `shell_exec`, `exec`, `system`; allowed: `proc_open([...])` | `child_process.exec`; allowed: `execFile` | `shell=True` — `S602` (ruff) | `Command::new("sh").arg("-c")`; `Command` takes arguments separately |
| final and read-only by default ("OOP") | `final_class` (PHP-CS-Fixer), `readonly` | `prefer-readonly` (typescript-eslint), `immutable-data` (eslint-plugin-functional) | `@dataclass(frozen=True)`, `typing.final` with a type checker | immutable by default — the compiler |
| inheritance depth ("OOP") | `DepthOfInheritance` (PHPMD) | `no-class-inheritance` (eslint-plugin-functional): bans it outright, stricter than the cap | — | no inheritance in the language |
| exhaustive branching over a closed set ("OOP", "model and data") | unhandled `match` arms (PHPStan) | `switch-exhaustiveness-check` (typescript-eslint) | `assert_never` with a type checker | `match` — the compiler |
| public setters in `Domain/` ("OOP") | — | — | — | — |
| call chain through foreign objects ("OOP") | — | — | — | — |
| dependency scan ("DRY, YAGNI and ready-made solutions") | `composer audit` | `npm audit` | `pip-audit` | `cargo audit` |
| secrets before push ("security") | `gitleaks` | `gitleaks` | `gitleaks` | `gitleaks` |
| direct SDK call past our entry point ("one capability") | `deptrac` rule | `no-restricted-imports` (ESLint) | `import-linter` contract | — |
| dispatcher called outside the seam (`docs/events.md`) | `deptrac` rule | `no-restricted-imports` (ESLint) | `import-linter` contract | — |
| naive time and "now" past the clock port ("database") | — | — | `DTZ` rules (ruff) | — |
| interface string literal in code ("language") | — | — | — | — |
| mutable module-level state ("one capability") | — | — | — | — |
| primitives in public `Domain/` signatures ("model and data") | — | — | — | — |
| a job class declares its lane (`docs/events.md`) | — | — | — | — |
| raw output outside the allow-list ("security") | — | — | — | — |
| `structure.md` and `capabilities.md` against the code ("one capability") | — | — | — | — |
| no writes outside the project directory ("one capability") | — | — | — | — |
| mutating use case called from a `GET` handler ("security") | — | — | — | — |
| token kept in `localStorage` ("security") | — | — | — | — |
| metric label values declared in code ("observability") | — | — | — | — |

Checked at the source on 2026-12-28: `phpmnd`, `DepthOfInheritance`,
`final_class`, the typescript-eslint and eslint-plugin-functional rules,
`PLR2004`, `S602`, the `DTZ` rules, `no-restricted-imports`, `cargo-mutants`,
`mutmut`, `import-linter`, `deptrac`, PHPStan's `match.unhandled`,
`composer audit`, `npm audit`, `pip-audit`, `cargo audit`, `gitleaks`,
`validator`, Diesel, SeaORM. That check confirms the tool or rule exists
under this name, not that it fits a given project. The remaining names —
the validation libraries and ORMs for PHP, TypeScript and Python, Infection,
Stryker, `log`, `tracing`, `typing.final`, `assert_never` — were written
from memory: check them at the source on the day the stack is chosen ("DRY,
YAGNI and ready-made solutions"), together with their current versions.
