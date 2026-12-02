from uuid import UUID
from pydantic import BaseModel

__all__ = ["PostgresTaskId"]


class PostgresTaskId(BaseModel):
    task_id: UUID
