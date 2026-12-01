from pydantic import Field
from typing import List, Optional

from ...models import AmoCRMEntity

__all__ = [
    "AmoCRMLeadWebhookEntity",
    "AmoCRMLeadWebhookEvents",
]


class AmoCRMLeadWebhookEntity(AmoCRMEntity):
    id: int = Field(
        ...,
        description="AmoCRM lead id",
    )


class AmoCRMLeadWebhookEvents(AmoCRMEntity):
    add: Optional[List[AmoCRMLeadWebhookEntity]] = Field(
        default=None,
        description="Added leads",
    )

    update: Optional[List[AmoCRMLeadWebhookEntity]] = Field(
        default=None,
        description="Updated leads",
    )
