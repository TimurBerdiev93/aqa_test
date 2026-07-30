from pathlib import Path

from pydantic import SecretStr

from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    api_base_url: str
    database_url: str
    request_timeout: float = 10.0

    admin_username: str
    admin_password: SecretStr


settings = Settings()
