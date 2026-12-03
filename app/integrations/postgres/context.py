import json
import asyncpg

from contextlib import asynccontextmanager
from typing import AsyncGenerator, Optional

from .session import PostgresSession
from .settings import PostgresSettings

__all__ = ["PostgresContext"]


class PostgresContext:
    def __init__(self, settings: Optional[PostgresSettings] = None) -> None:
        self._settings = settings or PostgresSettings()
        self._pool: Optional[asyncpg.Pool] = None

    @property
    def settings(self) -> PostgresSettings:
        return self._settings

    @staticmethod
    async def _setup_codecs(connection: asyncpg.Connection) -> None:
        for type_name in ("json", "jsonb"):
            await connection.set_type_codec(
                type_name,
                schema="pg_catalog",
                encoder=json.dumps,
                decoder=json.loads,
                format="text",
            )

    async def open(self) -> None:
        if self._pool is not None:
            return None

        self._pool = await asyncpg.create_pool(
            host=self._settings.host,
            port=self._settings.port,
            database=self._settings.database,
            user=self._settings.username,
            password=self._settings.password,
            init=self._setup_codecs,
        )

    @asynccontextmanager
    async def acquire(self) -> AsyncGenerator[PostgresSession, None]:
        if self._pool is None:
            raise RuntimeError(
                "PostgresContext is not open. "
                "Call 'await open()' first."
            )

        async with self._pool.acquire() as connection:
            yield PostgresSession(self, connection)

    async def close(self) -> None:
        if self._pool is not None:
            await self._pool.close()

        self._pool = None
