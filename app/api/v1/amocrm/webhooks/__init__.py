from fastapi import APIRouter

from .depends import get_amocrm_webhook
from .webhooks import on_webhook

__all__ = ["router"]

router = APIRouter(
    prefix="/webhooks",
    tags=["amocrm.webhooks"],
)

router.add_api_route(
    "",
    on_webhook,
    methods=["POST"],
    status_code=202,
)
