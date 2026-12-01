import logging
from fastapi import Depends

from .depends import get_webhook
from integrations.amocrm.webhooks.models import AmoCRMWebhook

logger = logging.getLogger(__name__)


async def on_webhook(webhook: AmoCRMWebhook = Depends(get_webhook)) -> None:
    logger.info(
        "Received amoCRM webhook: %s",
        webhook.model_dump(by_alias=True),
    )
