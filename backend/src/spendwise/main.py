"""Application entry point.

Run locally with `uv run fastapi dev src/spendwise/main.py`.
"""

from fastapi import APIRouter, FastAPI

from spendwise import __version__
from spendwise.core.config import Settings, get_settings
from spendwise.health.router import router as health_router

API_PREFIX = "/api/v1"


def create_app(settings: Settings | None = None) -> FastAPI:
    """Build the FastAPI app.

    Tests pass their own `settings`; the server uses the environment.
    """
    settings = settings or get_settings()

    app = FastAPI(title=settings.app_name, version=__version__, debug=settings.debug)
    # Routes read settings through `Depends(get_settings)`; this makes them see
    # the same settings the app was built with.
    app.dependency_overrides[get_settings] = lambda: settings

    api = APIRouter(prefix=API_PREFIX)
    api.include_router(health_router)
    app.include_router(api)

    return app


app = create_app()
