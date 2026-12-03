from functools import lru_cache
from .settings import HMACSettings

__all__ = ["get_hmac_settings"]


@lru_cache(maxsize=1)
def get_hmac_settings() -> HMACSettings:
    return HMACSettings()
