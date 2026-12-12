"""Unit tests for centralized application settings."""

from pathlib import Path

import pytest
from pydantic import SecretStr, ValidationError

from nutriagent.core.config import Settings, get_settings

ENVIRONMENT_KEYS = (
    "APP_NAME",
    "APP_ENV",
    "LOG_LEVEL",
    "DATABASE_URL",
    "REDIS_URL",
    "OLLAMA_BASE_URL",
    "CHAT_MODEL",
    "EMBEDDING_MODEL",
    "EMBEDDING_DIMENSIONS",
    "LANGFUSE_PUBLIC_KEY",
    "LANGFUSE_SECRET_KEY",
    "LANGFUSE_HOST",
)


@pytest.fixture(autouse=True)
def isolate_settings_sources(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    """Keep each test independent from the developer's shell and real .env file."""

    get_settings.cache_clear()
    for key in ENVIRONMENT_KEYS:
        monkeypatch.delenv(key, raising=False)
    monkeypatch.chdir(tmp_path)
    yield
    get_settings.cache_clear()


def test_default_settings() -> None:
    settings = Settings()

    assert settings.APP_NAME == "NutriAgent AI"
    assert settings.APP_ENV == "development"
    assert settings.LOG_LEVEL == "INFO"
    assert settings.DATABASE_URL.get_secret_value() == (
        "postgresql+asyncpg://nutriagent:nutriagent_dev@localhost:5432/nutriagent"
    )
    assert settings.REDIS_URL.get_secret_value() == "redis://localhost:6379/0"
    assert settings.OLLAMA_BASE_URL == "http://127.0.0.1:11434"
    assert settings.CHAT_MODEL == "qwen3.5:4b"
    assert settings.EMBEDDING_MODEL == "bge-m3:latest"
    assert settings.EMBEDDING_DIMENSIONS == 1024
    assert settings.LANGFUSE_PUBLIC_KEY is None
    assert settings.LANGFUSE_SECRET_KEY is None
    assert settings.LANGFUSE_HOST == "http://localhost:3000"


def test_environment_variables_override_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_NAME", "NutriAgent Test")
    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.setenv("EMBEDDING_DIMENSIONS", "768")
    monkeypatch.setenv("DATABASE_URL", "postgresql://user:password@localhost/test_db")

    settings = Settings()

    assert settings.APP_NAME == "NutriAgent Test"
    assert settings.APP_ENV == "test"
    assert settings.EMBEDDING_DIMENSIONS == 768
    assert settings.DATABASE_URL.get_secret_value() == (
        "postgresql://user:password@localhost/test_db"
    )


def test_settings_are_loaded_from_env_file(tmp_path: Path) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text(
        "APP_NAME=Loaded From File\nAPP_ENV=production\nEMBEDDING_DIMENSIONS=1536\n",
        encoding="utf-8",
    )

    settings = Settings(_env_file=env_file)

    assert settings.APP_NAME == "Loaded From File"
    assert settings.APP_ENV == "production"
    assert settings.EMBEDDING_DIMENSIONS == 1536


def test_invalid_app_env_is_rejected(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "staging")

    with pytest.raises(ValidationError):
        Settings()


@pytest.mark.parametrize("value", ["0", "-1", "not-an-integer"])
def test_invalid_embedding_dimensions_are_rejected(
    monkeypatch: pytest.MonkeyPatch, value: str
) -> None:
    monkeypatch.setenv("EMBEDDING_DIMENSIONS", value)

    with pytest.raises(ValidationError):
        Settings()


def test_secret_settings_are_masked_in_string_representations(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("DATABASE_URL", "postgresql://user:top-secret@localhost/db")
    monkeypatch.setenv("REDIS_URL", "redis://:redis-secret@localhost:6379/0")
    monkeypatch.setenv("LANGFUSE_SECRET_KEY", "langfuse-secret")

    settings = Settings()

    assert isinstance(settings.DATABASE_URL, SecretStr)
    assert isinstance(settings.REDIS_URL, SecretStr)
    assert isinstance(settings.LANGFUSE_SECRET_KEY, SecretStr)
    assert "top-secret" not in str(settings)
    assert "redis-secret" not in repr(settings)
    assert "langfuse-secret" not in repr(settings)
    assert str(settings.DATABASE_URL) == "**********"
    assert settings.LANGFUSE_SECRET_KEY is not None
    assert str(settings.LANGFUSE_SECRET_KEY) == "**********"
    assert settings.DATABASE_URL.get_secret_value() == (
        "postgresql://user:top-secret@localhost/db"
    )


def test_get_settings_returns_cached_instance(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_NAME", "First Instance")

    first = get_settings()
    monkeypatch.setenv("APP_NAME", "Second Instance")
    second = get_settings()

    assert first is second
    assert second.APP_NAME == "First Instance"

    get_settings.cache_clear()
    third = get_settings()

    assert third is not first
    assert third.APP_NAME == "Second Instance"
