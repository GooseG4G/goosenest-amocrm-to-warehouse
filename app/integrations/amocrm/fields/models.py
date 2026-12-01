from pydantic import BaseModel, Field
from typing import Any, List, Optional

from ..models import AmoCRMEntity

__all__ = [
    "AmoCRMFieldValue",
    "AmoCRMFieldEntity",
]


class AmoCRMFieldValue(BaseModel):
    value: Any = Field(
        ...,
        description="AmoCRM field value",
    )

    enum_id: Optional[int] = Field(
        default=None,
        description="AmoCRM field enumeration id",
    )

    enum_code: Optional[str] = Field(
        default=None,
        description="AmoCRM field enumeration code",
    )


class AmoCRMFieldEntity(AmoCRMEntity):
    id: Optional[int] = Field(
        default=None,
        description="AmoCRM field id",
    )

    field_id: Optional[int] = Field(
        default=None,
        description="AmoCRM field id in webhook payloads",
    )

    name: Optional[str] = Field(
        default=None,
        alias="field_name",
        description="AmoCRM field name",
    )

    code: Optional[str] = Field(
        default=None,
        alias="field_code",
        description="AmoCRM field code",
    )

    values: Optional[List[AmoCRMFieldValue]] = Field(
        default=None,
        description="AmoCRM field values",
    )
