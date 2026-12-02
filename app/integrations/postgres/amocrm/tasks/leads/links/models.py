from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel

from .....tasks.enums import PostgresTaskStatus

__all__ = ["PostgresAmoCRMLeadLinkTask"]


class PostgresAmoCRMLeadLinkTask(BaseModel):
    task_id: UUID
    lead_id: int
    status: PostgresTaskStatus
    error: Optional[str] = None
    created_at: datetime
    updated_at: datetime
