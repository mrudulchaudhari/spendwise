# Architecture Decision Records

An ADR records one decision: why it was made, and what it costs. ADRs are never
edited once accepted. To change a decision, write a new ADR and mark the old one
`Superseded by ADR-NNNN`.

Statuses: `Proposed` → `Accepted` → (`Deprecated` | `Superseded by ADR-NNNN`).

## Index

| ADR                                           | Title                                         | Status   |
| --------------------------------------------- | --------------------------------------------- | -------- |
| [0001](0001-record-architecture-decisions.md) | Record architecture decisions                 | Accepted |
| [0002](0002-python-toolchain.md)              | Python toolchain: uv, ruff, pyrefly, pytest   | Accepted |
| [0003](0003-api-first-monorepo.md)            | API-first monorepo                            | Accepted |
| [0004](0004-feature-module-layout.md)         | Organise backend code by feature module       | Accepted |
| [0005](0005-postgres-async-sqlalchemy.md)     | PostgreSQL with async SQLAlchemy and Alembic  | Accepted |
| [0006](0006-money-as-integer-paise.md)        | Store money as integer paise                  | Accepted |
| [0007](0007-server-side-regex-parsing.md)     | Parse SMS with rules on the server, not an LLM | Accepted |
| [0008](0008-web-ui-framework.md)              | Web UI framework                              | Proposed |
| [0009](0009-testing-strategy.md)              | Testing strategy: unit and integration tests  | Accepted |

## Template

Copy [template.md](template.md) to `NNNN-short-title.md`, using the next number.
