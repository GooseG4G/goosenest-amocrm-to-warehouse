import logging

from fastapi import Depends

from integrations.amocrm.webhooks.models import AmoCRMWebhook
from integrations.postgres.amocrm.events.leads.upserts.models import (
    PostgresAmoCRMLeadUpsertEvent,
)
from integrations.postgres.session import PostgresSession

from api.v1.depends import get_postgres_session

from .depends import get_webhook

logger = logging.getLogger(__name__)


async def on_webhook(
    webhook: AmoCRMWebhook = Depends(get_webhook),
    session: PostgresSession = Depends(get_postgres_session),
) -> None:
    # logger.info(
    #     "Received amoCRM webhook: %s",
    #     webhook.model_dump(by_alias=True),
    # )

    if webhook.leads is None:
        return None

    lead_ids = {
        lead.id
        for leads in (webhook.leads.add, webhook.leads.update)
        if leads is not None
        for lead in leads
    }

    if not lead_ids:
        return None

    query = """
        INSERT INTO amocrm_lead_upsert_events (lead_id)
        SELECT lead_id
        FROM UNNEST($1::BIGINT[]) AS input(lead_id)
        ON CONFLICT (lead_id)
        DO UPDATE SET
            revision = amocrm_lead_upsert_events.revision + 1,
            updated_at = NOW()
        RETURNING *
    """

    async with session.transaction():
        events = await session.fetch(
            PostgresAmoCRMLeadUpsertEvent,
            query,
            [*lead_ids],
        )

        logger.info(
            "amocrm.webhook ✅ Stored %s AmoCRM lead upsert events",
            len(events),
        )

    return None
