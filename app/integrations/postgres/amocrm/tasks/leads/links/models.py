from datetime import datetime
from typing import Optional

from pydantic import BaseModel

from .....tasks.enums import PostgresTaskStatus

__all__ = ["PostgresAmoCRMLeadLinkTask"]


class PostgresAmoCRMLeadLinkTask(BaseModel):
    lead_id: int
    status: PostgresTaskStatus
    revision: int
    error: Optional[str] = None
    created_at: datetime
    updated_at: datetime
