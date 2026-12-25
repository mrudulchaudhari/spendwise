# ADR-0009: Testing strategy: unit and integration tests

- Status: Accepted
- Date: 2026-12-25

## Context

Every module arrives as its own pull request. To trust each one on its own, a
pull request must prove its behaviour in two ways: the logic in isolation, and
the feature working through the real API and database.

## Decision

Tests live in two folders, selected with pytest markers:

```text
backend/tests/
├── unit/          # @pytest.mark.unit: no network, no database, no files
└── integration/   # @pytest.mark.integration: real app, real Postgres
```

- **Unit tests** cover pure logic: the parser, normalisation, status
  transitions, categorisation rules, settings. They run in milliseconds.
- **Integration tests** call the FastAPI app through httpx `AsyncClient` against
  a real Postgres database (docker-compose locally, a service container in CI).
  Each test runs inside a transaction that is rolled back.
- **Every pull request that adds behaviour adds both kinds** where both make
  sense. Pure modules (such as the parser) may have unit tests only; endpoints
  always get integration tests.
- **The LLM is never called in tests.** A fake client stands in for it (see the
  LLM ADR in M8). Paid evaluations are run by hand.
- CI runs `pytest -m unit` and `pytest -m integration` as separate steps, so a
  failure shows which kind broke.
- Coverage is reported in CI. No minimum is enforced yet.

## Consequences

- Fast feedback from unit tests; real confidence from integration tests.
- Running integration tests locally needs Docker (`docker compose up db`).
- Until M1 adds the database, "integration" means the app with no database.
