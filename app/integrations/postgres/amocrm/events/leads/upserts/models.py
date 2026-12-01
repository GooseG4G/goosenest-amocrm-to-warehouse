from datetime import datetime
from pydantic import BaseModel

__all__ = ["PostgresAmoCRMLeadUpsertEvent"]


class PostgresAmoCRMLeadUpsertEvent(BaseModel):
    lead_id: int
    revision: int
    created_at: datetime
    updated_at: datetime
