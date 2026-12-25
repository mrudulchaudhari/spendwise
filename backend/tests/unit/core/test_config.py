from collections.abc import Iterator

import pytest
from pydantic import ValidationError

from spendwise.core.config import Settings, get_settings


@pytest.fixture(autouse=True)
def clean_env(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    """Hide any SPENDWISE_* variables from the developer's shell."""
    for name in ("SPENDWISE_APP_NAME", "SPENDWISE_ENVIRONMENT", "SPENDWISE_DEBUG"):
        monkeypatch.delenv(name, raising=False)
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def make_settings() -> Settings:
    # `_env_file=None` keeps unit tests from reading a real .env file.
    return Settings(_env_file=None)


def test_defaults() -> None:
    settings = make_settings()

    assert settings.app_name == "Spendwise"
    assert settings.environment == "local"
    assert settings.debug is False


def test_reads_prefixed_environment_variables(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SPENDWISE_ENVIRONMENT", "production")
    monkeypatch.setenv("SPENDWISE_DEBUG", "true")

    settings = make_settings()

    assert settings.environment == "production"
    assert settings.debug is True


def test_ignores_unprefixed_variables(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ENVIRONMENT", "production")

    assert make_settings().environment == "local"


def test_rejects_unknown_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SPENDWISE_ENVIRONMENT", "staging")

    with pytest.raises(ValidationError, match="environment"):
        make_settings()


def test_settings_are_immutable() -> None:
    settings = make_settings()

    with pytest.raises(ValidationError):
        settings.debug = True


def test_get_settings_is_cached() -> None:
    assert get_settings() is get_settings()
