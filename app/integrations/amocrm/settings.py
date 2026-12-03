from datetime import timedelta
from typing import Optional

from pydantic import Field, HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict

__all__ = ["AmoCRMSettings"]


class AmoCRMSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        frozen=True,
        populate_by_name=True,
    )

    base_url: HttpUrl = Field(
        ...,
        alias="AMOCRM_BASE_URL",
        description="AmoCRM API base URL",
    )

    access_token: Optional[str] = Field(
        default=None,
        alias="AMOCRM_ACCESS_TOKEN",
        description="AmoCRM API access token",
    )

    transport_timeout: timedelta = Field(
        default=timedelta(seconds=30),
        alias="AMOCRM_TRANSPORT_TIMEOUT",
        description="AmoCRM transport timeout",
    )

    lead_link_field_id: int = Field(
        ...,
        alias="AMOCRM_LEAD_LINK_FIELD_ID",
        gt=0,
        description="AmoCRM lead custom field id for warehouse link",
    )
