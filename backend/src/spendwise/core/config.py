"""Application settings, read from environment variables and an optional `.env` file.

Every variable is prefixed with `SPENDWISE_`, for example `SPENDWISE_ENVIRONMENT=production`.
See `backend/.env.example` for the full list.
"""

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict

Environment = Literal["local", "test", "production"]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="SPENDWISE_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        frozen=True,
    )

    app_name: str = "Spendwise"
    environment: Environment = "local"
    debug: bool = False


@lru_cache
def get_settings() -> Settings:
    """Return the process-wide settings, read once on first use."""
    return Settings()
