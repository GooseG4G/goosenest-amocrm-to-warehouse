from pydantic import Field
from typing import List, Optional

from ..models import AmoCRMEntity
from ..collections.models import AmoCRMCollection
from ..fields.models import AmoCRMFieldEntity

__all__ = [
    "AmoCRMCompanyEntity",
    "AmoCRMCompanyEntities",
    "AmoCRMCompanyCollection",
]


class AmoCRMCompanyEntity(AmoCRMEntity):
    id: Optional[int] = Field(
        default=None,
        description="AmoCRM company id",
    )

    name: Optional[str] = Field(
        default=None,
        description="AmoCRM company name",
    )

    fields: Optional[List[AmoCRMFieldEntity]] = Field(
        default=None,
        alias="custom_fields_values",
        description="AmoCRM company field values",
    )


class AmoCRMCompanyEntities(AmoCRMEntity):
    companies: Optional[List[AmoCRMCompanyEntity]] = Field(
        default=None,
        description="AmoCRM companies",
    )


class AmoCRMCompanyCollection(AmoCRMCollection):
    embedded: Optional[AmoCRMCompanyEntities] = Field(
        default=None,
        alias="_embedded",
        description="AmoCRM company collection data",
    )
