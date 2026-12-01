from typing import TypeVar
from pydantic import BaseModel

__all__ = ["PostgresResultT"]


PostgresResultT = TypeVar(
    "PostgresResultT",
    bound=BaseModel,
)
