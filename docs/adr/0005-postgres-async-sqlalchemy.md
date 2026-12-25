# ADR-0005: PostgreSQL with async SQLAlchemy and Alembic

- Status: Accepted
- Date: 2026-12-25

## Context

We need a relational store with unique constraints (for deduplication), good
date queries (for insights), and a clear migration history. The API also waits
on network calls such as the LLM, so async I/O fits FastAPI well.

## Decision

- **PostgreSQL 16:** run with docker-compose locally and as a service container
  in CI.
- **SQLAlchemy 2.0** in async mode with **asyncpg**, using typed `Mapped[...]`
  columns.
- **Alembic** for migrations, generated with autogenerate and reviewed by hand.
- Tests run against a real Postgres database, not SQLite, so they exercise the
  same constraints and SQL as production.

## Consequences

- Async needs some care, for example no lazy loading. Relationships are loaded
  explicitly.
- Tests need Docker locally, or the Postgres service in CI.
