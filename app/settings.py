from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):

    # discogs API credentials
    discogs_consumer_key: SecretStr
    discogs_consumer_secret: SecretStr
    base_url: str = "https://api.discogs.com"

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        extra="ignore"
    )


settings = Settings()
