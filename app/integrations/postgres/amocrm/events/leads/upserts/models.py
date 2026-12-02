from datetime import datetime
from uuid import UUID
from pydantic import BaseModel

__all__ = ["PostgresAmoCRMLeadUpsertEvent"]


class PostgresAmoCRMLeadUpsertEvent(BaseModel):
    event_id: UUID
    lead_id: int
    revision: int
    timestamp: datetime
