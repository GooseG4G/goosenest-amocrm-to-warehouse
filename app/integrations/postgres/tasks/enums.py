from enum import StrEnum

__all__ = [
    "PostgresTaskStatus",
    "PostgresTaskType",
]


class PostgresTaskStatus(StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    SUCCESS = "success"
    FAILURE = "failure"


class PostgresTaskType(StrEnum):
    STATUS = "task_status"
