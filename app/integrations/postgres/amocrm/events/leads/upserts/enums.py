from enum import StrEnum

__all__ = ["PostgresAmoCRMLeadUpsertEventColumn"]


class PostgresAmoCRMLeadUpsertEventColumn(StrEnum):
    EVENT_ID = "event_id"
    LEAD_ID = "lead_id"
    REVISION = "revision"
    TIMESTAMP = "timestamp"
