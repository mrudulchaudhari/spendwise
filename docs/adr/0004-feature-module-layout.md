# ADR-0004: Organise backend code by feature module

- Status: Accepted
- Date: 2026-12-25

## Context

Grouping code by technical layer (`routers/`, `models/`, `services/`) spreads
one feature across many folders. We want each module PR to stay together so it
is easy to read and review.

## Decision

```text
backend/src/spendwise/
├── main.py            # app factory, includes routers
├── core/              # settings, db, security, errors (shared code)
└── <feature>/         # auth, categories, transactions, ingest, ...
    ├── router.py      # HTTP only
    ├── schemas.py     # Pydantic request and response models
    ├── models.py      # SQLAlchemy tables
    └── service.py     # business logic, no FastAPI imports
```

Rules:

- Routers call services; services do not import routers.
- A feature uses another feature only through that feature's `service.py`.
- Pure domain logic (for example the SMS parser) has no database or HTTP code.
- API schemas are kept separate from database models.

## Consequences

- Each module PR mostly adds one new folder.
- Separate schemas and models mean some duplicated fields. In return, the API
  can change without changing the database, and the other way round.

## Alternatives considered

- **SQLModel (one class as both table and schema):** less code, but it ties the
  API to the database layout. Rejected.
