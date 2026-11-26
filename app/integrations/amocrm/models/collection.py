from typing import Optional
from pydantic import BaseModel, Field, HttpUrl

__all__ = [
    "AmoCRMCollectionLink",
    "AmoCRMCollectionLinks",
    "AmoCRMCollection",
]


class AmoCRMCollectionLink(BaseModel):
    href: HttpUrl = Field(
        ...,
        description="AmoCRM HAL link URL",
    )


class AmoCRMCollectionLinks(BaseModel):
    self: AmoCRMCollectionLink = Field(
        ...,
        description="AmoCRM self link",
    )

    next: Optional[AmoCRMCollectionLink] = Field(
        default=None,
        description="AmoCRM next page link",
    )

    first: Optional[AmoCRMCollectionLink] = Field(
        default=None,
        description="AmoCRM first page link",
    )

    prev: Optional[AmoCRMCollectionLink] = Field(
        default=None,
        description="AmoCRM previous page link",
    )


class AmoCRMCollection(BaseModel):
    page: Optional[int] = Field(
        default=None,
        alias="_page",
        ge=1,
        description="AmoCRM collection page",
    )
        
    total: Optional[int] = Field(
        default=None,
        alias="_total_items",
        ge=0,
        description="AmoCRM collection total items",
    )

    links: Optional[AmoCRMCollectionLinks] = Field(
        default=None,
        alias="_links",
        description="AmoCRM collection links",
    )
