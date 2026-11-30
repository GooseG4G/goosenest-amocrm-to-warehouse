import httpx
from functools import lru_cache

from .settings import AmoCRMSettings

__all__ = [
    "get_amocrm_settings",
    "get_amocrm_client",
]


@lru_cache(maxsize=1)
def get_amocrm_settings() -> AmoCRMSettings:
    return AmoCRMSettings()


@lru_cache(maxsize=1)
def get_amocrm_client() -> httpx.AsyncClient:
    settings = get_amocrm_settings()

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
    }

    if settings.access_token:
        headers["Authorization"] = f"Bearer {settings.access_token}"

    client = httpx.AsyncClient(
        base_url=str(settings.base_url).rstrip("/"),
        headers=headers,
        timeout=settings.transport_timeout.total_seconds(),
    )

    return client