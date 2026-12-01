from enum import StrEnum

__all__ = ["PostgresTaskStatus"]


class PostgresTaskStatus(StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    SUCCESS = "success"
    FAILURE = "failure"
