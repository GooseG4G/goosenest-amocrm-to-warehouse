from pydantic import Field
from typing import List, Optional

from ..models import AmoCRMEntity
from ..collections.models import AmoCRMCollection

__all__ = [
    "AmoCRMTagEntity",
    "AmoCRMTagEntities",
    "AmoCRMTagCollection",
]


class AmoCRMTagEntity(AmoCRMEntity):
    id: Optional[int] = Field(
        default=None,
        description="AmoCRM tag id",
    )

    name: Optional[str] = Field(
        default=None,
        description="AmoCRM tag name",
    )

    color: Optional[str] = Field(
        default=None,
        description="AmoCRM tag color",
    )


class AmoCRMTagEntities(AmoCRMEntity):
    tags: Optional[List[AmoCRMTagEntity]] = Field(
        default=None,
        description="AmoCRM tags",
    )


class AmoCRMTagCollection(AmoCRMCollection):
    embedded: Optional[AmoCRMTagEntities] = Field(
        default=None,
        alias="_embedded",
        description="AmoCRM tag collection data",
    )
