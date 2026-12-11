"""Centralized application settings loaded from environment variables and .env."""

from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Validated settings for the NutriAgent application.

    Values are loaded when a ``Settings`` instance is created. Environment variables
    override values from the ``.env`` file, and constructor arguments have higher
    priority than both.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        env_ignore_empty=True,
        extra="ignore",
        validate_default=True,
    )

    # Application
    APP_NAME: str = "NutriAgent AI"
    APP_ENV: Literal["development", "test", "production"] = "development"
    LOG_LEVEL: str = "INFO"

    # Service connection strings may contain credentials, so keep them masked by default.
    DATABASE_URL: SecretStr = SecretStr(
        "postgresql+asyncpg://nutriagent:nutriagent_dev@localhost:5432/nutriagent"
    )
    REDIS_URL: SecretStr = SecretStr("redis://localhost:6379/0")

    # Model service
    OLLAMA_BASE_URL: str = "http://127.0.0.1:11434"
    CHAT_MODEL: str = "qwen3.5:4b"
    EMBEDDING_MODEL: str = "bge-m3:latest"
    EMBEDDING_DIMENSIONS: int = Field(default=1024, gt=0)

    # Optional Langfuse observability settings
    LANGFUSE_PUBLIC_KEY: str | None = None
    LANGFUSE_SECRET_KEY: SecretStr | None = None
    LANGFUSE_HOST: str = "http://localhost:3000"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return the process-wide cached settings instance.

    The environment and ``.env`` file are read on the first call, not at module import.
    Call ``get_settings.cache_clear()`` after intentionally changing configuration
    during tests or process reconfiguration.
    """

    return Settings()
