from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

__all__ = ["PostgresSettings"]


class PostgresSettings(BaseSettings):
    model_config = SettingsConfigDict(
        frozen=True,
        populate_by_name=True,
    )

    host: str = Field(
        default="postgres",
        alias="POSTGRES_HOST",
    )

    port: int = Field(
        default=5432,
        alias="POSTGRES_PORT",
    )

    database: str = Field(
        ...,
        alias="POSTGRES_DATABASE",
    )

    username: str = Field(
        ...,
        alias="POSTGRES_USERNAME",
    )

    password: str = Field(
        ...,
        alias="POSTGRES_PASSWORD",
    )
