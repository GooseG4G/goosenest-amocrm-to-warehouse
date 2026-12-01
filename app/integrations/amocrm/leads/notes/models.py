from typing import Any, Dict, List, Optional

from pydantic import Field

from ...collections.models import AmoCRMCollection
from ...models import AmoCRMEntity

__all__ = [
    "AmoCRMLeadNoteEntity",
    "AmoCRMLeadNoteEntities",
    "AmoCRMLeadNoteCollection",
]


class AmoCRMLeadNoteEntity(AmoCRMEntity):
    id: Optional[int] = Field(
        default=None,
        description="AmoCRM lead note id",
    )

    created_by: Optional[int] = Field(
        default=None,
        description="AmoCRM note creator user id",
    )

    entity_id: Optional[int] = Field(
        default=None,
        description="AmoCRM note entity id",
    )

    note_type: Optional[str] = Field(
        default=None,
        description="AmoCRM note type",
    )

    params: Optional[Dict[str, Any]] = Field(
        default=None,
        description="AmoCRM note params",
    )

    created_at: Optional[int] = Field(
        default=None,
        description="AmoCRM note creation timestamp",
    )

    updated_at: Optional[int] = Field(
        default=None,
        description="AmoCRM note update timestamp",
    )


class AmoCRMLeadNoteEntities(AmoCRMEntity):
    notes: Optional[List[AmoCRMLeadNoteEntity]] = Field(
        default=None,
        description="AmoCRM lead notes",
    )


class AmoCRMLeadNoteCollection(AmoCRMCollection):
    embedded: Optional[AmoCRMLeadNoteEntities] = Field(
        default=None,
        alias="_embedded",
        description="AmoCRM lead notes collection data",
    )
