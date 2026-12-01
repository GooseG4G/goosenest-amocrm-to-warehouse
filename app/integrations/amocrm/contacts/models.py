from pydantic import Field
from typing import List, Optional

from ..models import AmoCRMEntity
from ..collections.models import AmoCRMCollection
from ..fields.models import AmoCRMFieldEntity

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

    first_name: Optional[str] = Field(
        default=None,
        description="AmoCRM contact first name",
    )

    last_name: Optional[str] = Field(
        default=None,
        description="AmoCRM contact last name",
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
