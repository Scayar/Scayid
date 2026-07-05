"""Application configuration."""

from __future__ import annotations

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SCAYID_", env_file=".env", extra="ignore")

    default_output_dir: Path = Path("./output")
    default_source: str = "faker"
    request_timeout: int = 10
    max_retries: int = 5
    avatar_size: int = 400
    offline_mode: bool = False


settings = Settings()
