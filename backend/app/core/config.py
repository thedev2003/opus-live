# backend/app/core/config.py
from typing import Literal

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: Literal["local", "production"] = "production"
    database_url: str | None = None
    test_database_url: str | None = None
    jwt_secret: str

    @model_validator(mode="after")
    def require_database_url_for_environment(self) -> "Settings":
        if self.app_env == "local" and not self.test_database_url:
            raise ValueError("TEST_DATABASE_URL is required when APP_ENV=local")
        if self.app_env == "production" and not self.database_url:
            raise ValueError("DATABASE_URL is required when APP_ENV=production")
        return self

    @property
    def active_database_url(self) -> str:
        database_url = (
            self.test_database_url if self.app_env == "local" else self.database_url
        )
        if database_url is None:
            raise ValueError(f"No database URL configured for APP_ENV={self.app_env}")
        return database_url

    model_config = SettingsConfigDict(
        env_file=".env",  # Loaded relative to where you run uvicorn (backend/)
        env_file_encoding="utf-8",
        extra="ignore",
    )


# Single shared instance imported across the entire app
settings = Settings()