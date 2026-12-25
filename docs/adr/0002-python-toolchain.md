# ADR-0002: Python toolchain: uv, ruff, pyrefly, pytest

- Status: Accepted
- Date: 2026-12-25

## Context

We want fast, reproducible installs and one quick set of checks that runs the
same way locally and in CI.

## Decision

- **Python 3.13**, pinned in `.python-version`.
- **uv** manages the environment and dependencies. `uv.lock` is committed, and CI
  installs with `uv sync --locked`.
- **ruff** handles linting and formatting, replacing flake8, isort and black.
- **pyrefly** checks types. All new code has type annotations.
- **pytest** runs the tests, with `pytest-asyncio` for async code.

All tool configuration lives in `backend/pyproject.toml`.

## Consequences

- Only one tool (uv) is needed to set up the project.
- pyrefly is newer than mypy, so its rules and edge cases may change between
  versions. Pin its version and upgrade on purpose.

## Alternatives considered

- **Poetry or pip-tools:** slower, and they need more tools alongside them.
- **mypy:** mature, but slower; pyrefly was chosen as part of the learning goals.
