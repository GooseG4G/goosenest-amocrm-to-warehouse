from functools import lru_cache
from typing import AsyncContextManager

from .context import PostgresContext
from .session import PostgresSession
from .settings import PostgresSettings

__all__ = [
    "get_postgres_settings",
    "get_postgres_context",
    "get_postgres_session",
]


@lru_cache(maxsize=1)
def get_postgres_settings() -> PostgresSettings:
    return PostgresSettings()


@lru_cache(maxsize=1)
def get_postgres_context() -> PostgresContext:
    return PostgresContext(get_postgres_settings())


def get_postgres_session() -> AsyncContextManager[PostgresSession]:
    return get_postgres_context().acquire()
