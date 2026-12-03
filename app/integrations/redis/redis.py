from functools import lru_cache

from .settings import RedisSettings

__all__ = ["get_redis_settings"]


@lru_cache(maxsize=1)
def get_redis_settings() -> RedisSettings:
    return RedisSettings()
