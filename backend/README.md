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

### Run the API

```bash
cp .env.example .env                       # optional; defaults work
uv run fastapi dev src/spendwise/main.py   # auto-reload on http://127.0.0.1:8000
```

- Health check: <http://127.0.0.1:8000/api/v1/health>
- Interactive API docs: <http://127.0.0.1:8000/docs>

Settings come from `SPENDWISE_*` environment variables or `.env`
(see `.env.example` and `src/spendwise/core/config.py`).

### Checks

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
  main.py           create_app(): builds the app, mounts routers under /api/v1
  core/             shared code: settings (db and security later)
  health/           GET /api/v1/health
tests/unit/         fast tests, no I/O (ADR-0009)
tests/integration/  tests through the real app and database
```
