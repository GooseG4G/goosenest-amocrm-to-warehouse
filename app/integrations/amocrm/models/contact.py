from typing import List, Optional

from pydantic import Field

from .base import AmoCRMEntity
from .collection import AmoCRMCollection
from .field import AmoCRMFieldEntity

__all__ = [
    "AmoCRMContactEntity",
    "AmoCRMContactEntities",
    "AmoCRMContactCollection",
]


class AmoCRMContactEntity(AmoCRMEntity):
    id: Optional[int] = Field(
        default=None,
        description="AmoCRM contact id",
    )

    name: Optional[str] = Field(
        default=None,
        description="AmoCRM contact name",
    )

    fields: Optional[List[AmoCRMFieldEntity]] = Field(
        default=None,
        alias="custom_fields_values",
        description="AmoCRM contact field values",
    )


class AmoCRMContactEntities(AmoCRMEntity):
    contacts: Optional[List[AmoCRMContactEntity]] = Field(
        default=None,
        description="AmoCRM contacts",
    )


class AmoCRMContactCollection(AmoCRMCollection):
    embedded: Optional[AmoCRMContactEntities] = Field(
        default=None,
        alias="_embedded",
        description="AmoCRM contact collection data",
    )
