from pydantic import Field
from typing import Any, Dict, List, Optional

from ..models import AmoCRMEntity
from ..collections.models import AmoCRMCollection

__all__ = [
    "AmoCRMLinkEntity",
    "AmoCRMLinkEntities",
    "AmoCRMLinksCollection",
]


class AmoCRMLinkEntity(AmoCRMEntity):
    to_entity_id: int = Field(
        ...,
        description="AmoCRM linked entity id",
    )

    to_entity_type: str = Field(
        ...,
        description="AmoCRM linked entity type",
    )

    metadata: Optional[Dict[str, Any]] = Field(
        default=None,
        description="AmoCRM link metadata",
    )


class AmoCRMLinkEntities(AmoCRMEntity):
    links: Optional[List[AmoCRMLinkEntity]] = Field(
        default=None,
        description="AmoCRM entity links",
    )


class AmoCRMLinksCollection(AmoCRMCollection):
    embedded: Optional[AmoCRMLinkEntities] = Field(
        default=None,
        alias="_embedded",
        description="AmoCRM entity link collection data",
    )
