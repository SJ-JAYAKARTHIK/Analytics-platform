from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


def _normalize_optional_str(value: str | None) -> str | None:
    if value is None:
        return None
    stripped = value.strip()
    if not stripped or (stripped.startswith("<") and stripped.endswith(">")):
        return None
    return stripped


class Settings(BaseSettings):
    """Application settings loaded from environment variables and optional .env file."""

    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    app_name: str = "Analytics Platform API"
    app_env: Literal["development", "test", "staging", "production"] = "development"
    backend_port: int = Field(default=8000, ge=1, le=65535)
    frontend_url: str = "http://localhost:3000"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"

    database_url: SecretStr | None = None
    storage_backend: Literal["local", "s3"] = "local"
    local_storage_path: str = "./storage"

    supabase_url: str | None = None
    supabase_jwks_url: str | None = None
    supabase_service_role_key: SecretStr | None = None

    @field_validator("frontend_url")
    @classmethod
    def _clean_frontend_url(cls, value: str) -> str:
        return value.strip().rstrip("/")

    @field_validator("supabase_url", "supabase_jwks_url", mode="before")
    @classmethod
    def _clean_optional_urls(cls, value: str | None) -> str | None:
        return _normalize_optional_str(value)

    @field_validator("database_url", "supabase_service_role_key", mode="before")
    @classmethod
    def _clean_optional_secrets(cls, value: str | SecretStr | None) -> str | SecretStr | None:
        if isinstance(value, SecretStr):
            cleaned = _normalize_optional_str(value.get_secret_value())
            return SecretStr(cleaned) if cleaned else None
        return _normalize_optional_str(value)


@lru_cache
def get_settings() -> Settings:
    """Return cached Settings instance."""
    return Settings()
