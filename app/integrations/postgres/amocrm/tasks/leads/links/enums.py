from enum import StrEnum

__all__ = ["PostgresAmoCRMLeadLinkTaskColumn"]


class PostgresAmoCRMLeadLinkTaskColumn(StrEnum):
    TASK_ID = "task_id"
    LEAD_ID = "lead_id"
    STATUS = "status"
    ERROR = "error"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"
