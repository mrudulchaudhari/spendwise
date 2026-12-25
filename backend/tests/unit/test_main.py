from spendwise import __version__
from spendwise.core.config import Settings
from spendwise.main import API_PREFIX, create_app


def test_app_uses_given_settings() -> None:
    app = create_app(Settings(_env_file=None, app_name="Test App", debug=True))

    assert app.title == "Test App"
    assert app.version == __version__
    assert app.debug is True


def test_routes_are_versioned() -> None:
    paths = create_app(Settings(_env_file=None)).openapi()["paths"]

    assert paths
    assert all(path.startswith(f"{API_PREFIX}/") for path in paths)


def test_health_has_stable_operation_id() -> None:
    # Generated API clients name their methods after operation ids (ADR-0003).
    paths = create_app(Settings(_env_file=None)).openapi()["paths"]

    assert paths[f"{API_PREFIX}/health"]["get"]["operationId"] == "get_health"
