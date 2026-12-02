from pydantic import BaseModel

__all__ = ["PostgresAmoCRMLeadId"]


class PostgresAmoCRMLeadId(BaseModel):
    lead_id: int
