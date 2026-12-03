from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

__all__ = ["RedisSettings"]


class RedisSettings(BaseSettings):
    model_config = SettingsConfigDict(
        frozen=True,
        populate_by_name=True
    )

    host: str = Field(
        default="redis",
        alias="REDIS_HOST"
    )

    port: int = Field(
        default=6379,
        gt=0,
        le=65535,
        alias="REDIS_PORT",
    )

    username: str = Field(
        default="goosenest-amocrm-to-warehouse",
        alias="REDIS_USERNAME",
    )

    password: str = Field(
        ...,
        alias="REDIS_PASSWORD"
    )

    broker_database: int = Field(
        default=0,
        ge=0,
        le=15,
        alias="REDIS_BROKER_DATABASE",
    )

    backend_database: int = Field(
        default=1,
        ge=0,
        le=15,
        alias="REDIS_BACKEND_DATABASE",
    )

    @property
    def broker_url(self) -> str:
        url = (
            f"redis://{self.username}:{self.password}"
            f"@{self.host}:{self.port}/{self.broker_database}"
        )

        return url

    @property
    def backend_url(self) -> str:
        url = (
            f"redis://{self.username}:{self.password}"
            f"@{self.host}:{self.port}/{self.backend_database}"
        )

        return url
