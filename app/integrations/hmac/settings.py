from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

__all__ = ["HMACSettings"]


class HMACSettings(BaseSettings):
    model_config = SettingsConfigDict(
        frozen=True,
        populate_by_name=True,
    )

    secret_key: str = Field(
        ...,
        alias="HMAC_SECRET_KEY",
        min_length=32,
    )
