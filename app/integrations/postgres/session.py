from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .context import PostgresContext

import asyncpg

from typing import (
    Any,
    AsyncGenerator,
    Iterable,
    List,
    Optional,
    Sequence,
    Type,
)

from contextlib import asynccontextmanager

from .types import PostgresResultT
from .settings import PostgresSettings

__all__ = ["PostgresSession"]


class PostgresSession:
    def __init__(
        self,
        context: PostgresContext,
        connection: asyncpg.Connection,
    ) -> None:
        self._context = context
        self._connection = connection

    @property
    def settings(self) -> PostgresSettings:
        return self._context.settings

    @asynccontextmanager
    async def transaction(self) -> AsyncGenerator[PostgresSession, None]:
        async with self._connection.transaction():
            yield self

    async def execute(
        self,
        query: str,
        *args: Any,
        timeout: Optional[float] = None,
    ) -> str:
        result = await self._connection.execute(
            query,
            *args,
            timeout=timeout
        )

        return result

    async def executemany(
        self,
        query: str,
        argument_sets: Iterable[Sequence[Any]],
        *,
        timeout: Optional[float] = None,
    ) -> None:
        await self._connection.executemany(
            query,
            argument_sets,
            timeout=timeout,
        )

    async def fetch(
        self,
        model: Type[PostgresResultT],
        query: str,
        *args: Any,
        timeout: Optional[float] = None,
    ) -> List[PostgresResultT]:
        records = await self._connection.fetch(
            query,
            *args,
            timeout=timeout
        )

        results = [
            model.model_validate({**record})
            for record in records
        ]

        return results

    async def fetchmany(
        self,
        model: Type[PostgresResultT],
        query: str,
        argument_sets: Iterable[Sequence[Any]],
        *,
        timeout: Optional[float] = None,
    ) -> List[PostgresResultT]:
        records = await self._connection.fetchmany(
            query,
            argument_sets,
            timeout=timeout,
        )

        results = [
            model.model_validate({**record})
            for record in records
        ]

        return results

    async def fetchrow(
        self,
        model: Type[PostgresResultT],
        query: str,
        *args: Any,
        timeout: Optional[float] = None,
    ) -> Optional[PostgresResultT]:
        record = await self._connection.fetchrow(query, *args, timeout=timeout)

        if record is None:
            return None

        return model.model_validate({**record})

    async def fetchval(
        self,
        query: str,
        *args: Any,
        column: int = 0,
        timeout: Optional[float] = None,
    ) -> Any:
        result = await self._connection.fetchval(
            query,
            *args,
            column=column,
            timeout=timeout,
        )

        return result
