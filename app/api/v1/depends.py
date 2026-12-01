from typing import AsyncGenerator

from integrations.postgres import get_postgres_context
from integrations.postgres.session import PostgresSession

__all__ = ["get_postgres_session"]


async def get_postgres_session() -> AsyncGenerator[PostgresSession, None]:
    context = get_postgres_context()

    async with context.acquire() as session:
        yield session
