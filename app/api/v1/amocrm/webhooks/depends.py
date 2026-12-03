import qs_codec

from pydantic import ValidationError
from fastapi import HTTPException, Request, status

from integrations.amocrm.webhooks.models import AmoCRMWebhook

__all__ = ["get_amocrm_webhook"]


async def get_amocrm_webhook(request: Request) -> AmoCRMWebhook:
    body = await request.body()

    try:
        data = qs_codec.decode(
            body.decode(
                encoding="utf-8",
                errors="strict",
            )
        )

        return AmoCRMWebhook.model_validate(data)

    except (TypeError, ValueError, ValidationError) as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Invalid amoCRM webhook",
        ) from error
