import qs_codec

from pydantic import ValidationError
from fastapi import status, Request, HTTPException

from integrations.amocrm.models.webhooks import AmoCRMWebhook

__all__ = ["get_webhook"]


async def get_webhook(request: Request) -> AmoCRMWebhook:
    body = await request.body()

    try:
        data = qs_codec.decode(
            body.decode(
                encoding="utf-8",
                errors="strict"
            )
        )

        webhook = (
            AmoCRMWebhook
            .model_validate(data)
        )

        return webhook

    except (TypeError, ValueError, ValidationError) as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Invalid amoCRM webhook",
        ) from error
