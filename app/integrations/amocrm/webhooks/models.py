from pydantic import Field
from typing import Optional

from ..models import AmoCRMEntity
from .leads.models import AmoCRMLeadWebhookEvents

__all__ = ["AmoCRMWebhook"]


class AmoCRMWebhook(AmoCRMEntity):
    leads: Optional[AmoCRMLeadWebhookEvents] = Field(
        default=None,
        description="AmoCRM lead webhook events",
    )
