from pydantic import Field
from typing import List, Optional

from ..models import AmoCRMEntity
from ..collections.models import AmoCRMCollection
from ..fields.models import AmoCRMFieldEntity

__all__ = [
    "AmoCRMLeadEntity",
    "AmoCRMLeadEntities",
    "AmoCRMLeadCollection",
]


class AmoCRMLeadEntity(AmoCRMEntity):
    id: Optional[int] = Field(
        default=None,
        description="AmoCRM lead id",
    )

    name: Optional[str] = Field(
        default=None,
        description="AmoCRM lead name",
    )

    price: Optional[int] = Field(
        default=None,
        ge=0,
        description="AmoCRM lead budget",
    )

    status_id: Optional[int] = Field(
        default=None,
        description="AmoCRM lead status id",
    )

    pipeline_id: Optional[int] = Field(
        default=None,
        description="AmoCRM lead pipeline id",
    )

    responsible_user_id: Optional[int] = Field(
        default=None,
        description="AmoCRM lead responsible user id",
    )

    custom_fields_values: Optional[List[AmoCRMFieldEntity]] = Field(
        default=None,
        description="AmoCRM lead field values",
    )


class AmoCRMLeadEntities(AmoCRMEntity):
    leads: Optional[List[AmoCRMLeadEntity]] = Field(
        default=None,
        description="AmoCRM leads",
    )


class AmoCRMLeadCollection(AmoCRMCollection):
    embedded: Optional[AmoCRMLeadEntities] = Field(
        default=None,
        alias="_embedded",
        description="AmoCRM lead collection data",
    )
