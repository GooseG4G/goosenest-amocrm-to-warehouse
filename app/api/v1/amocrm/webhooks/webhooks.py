import logging

from fastapi import APIRouter, Depends, status
from integrations.amocrm.models.webhooks import AmoCRMWebhook

from .depends import get_webhook


router = APIRouter(
    prefix="/webhooks",
    tags=["amocrm.webhooks"],
)

logger = logging.getLogger(__name__)


@router.post("", status_code=status.HTTP_202_ACCEPTED)
async def receive_webhook(webhook: AmoCRMWebhook = Depends(get_webhook)):
    logger.info(
        "Received amoCRM webhook: %s",
        webhook.model_dump(by_alias=True),
    )

__all__ = ["router"]
