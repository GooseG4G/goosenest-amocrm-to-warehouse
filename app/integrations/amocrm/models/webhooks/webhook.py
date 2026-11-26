from typing import Optional

from pydantic import Field

from ..base import AmoCRMEntity
from .lead import AmoCRMLeadWebhookEvents

__all__ = ["AmoCRMWebhook"]


class AmoCRMWebhook(AmoCRMEntity):
    leads: Optional[AmoCRMLeadWebhookEvents] = Field(
        default=None,
        description="AmoCRM lead webhook events",
    )
