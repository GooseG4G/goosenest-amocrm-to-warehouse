from enum import StrEnum

__all__ = ["PostgresAmoCRMTable"]


class PostgresAmoCRMTable(StrEnum):
    LEAD_LINK_TASKS = "amocrm_lead_link_tasks"
    LEAD_UPSERT_EVENTS = "amocrm_lead_upsert_events"
