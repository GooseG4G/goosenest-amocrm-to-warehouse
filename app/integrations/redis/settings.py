from urllib.parse import urlsplit, urlunsplit

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

__all__ = ["RedisSettings"]


class RedisSettings(BaseSettings):
    model_config = SettingsConfigDict(frozen=True, populate_by_name=True)

    url: str = Field(default="redis://redis:6379", alias="REDIS_URL")
    username: str = Field(
        default="goosenest-amocrm-to-warehouse",
        alias="REDIS_USERNAME",
    )
    password: str = Field(..., alias="REDIS_PASSWORD")
    broker_database: int = Field(default=0, alias="REDIS_BROKER_DATABASE", ge=0)
    backend_database: int = Field(default=1, alias="REDIS_BACKEND_DATABASE", ge=0)

    def database_url(self, database: int) -> str:
        parts = urlsplit(self.url)
        host = parts.hostname or "redis"
        port = f":{parts.port}" if parts.port else ""
        return urlunsplit((
            parts.scheme,
            f"{self.username}:{self.password}@{host}{port}",
            f"/{database}",
            "",
            "",
        ))

    @property
    def broker_url(self) -> str:
        return self.database_url(self.broker_database)

    @property
    def backend_url(self) -> str:
        return self.database_url(self.backend_database)
