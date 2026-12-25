# Spendwise backend

FastAPI service. See the [roadmap](../docs/roadmap.md) and
[architecture decisions](../docs/adr/README.md).

## Development

Requires [uv](https://docs.astral.sh/uv/). It installs the right Python
version (3.13) by itself.

```bash
cd backend
uv sync                         # create .venv and install everything
```

| Check        | Command                         |
| ------------ | ------------------------------- |
| Lint         | `uv run ruff check .`           |
| Format       | `uv run ruff format .`          |
| Type check   | `uv run pyrefly check`          |
| All tests    | `uv run pytest`                 |
| Unit only    | `uv run pytest -m unit`         |
| Integration  | `uv run pytest -m integration`  |
| Coverage     | `uv run pytest --cov`           |

## Layout

```text
src/spendwise/      application code, one package per feature (ADR-0004)
tests/unit/         fast tests, no I/O (ADR-0009)
tests/integration/  tests through the real app and database
```
