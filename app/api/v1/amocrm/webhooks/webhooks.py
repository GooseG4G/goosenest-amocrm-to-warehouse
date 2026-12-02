import logging

from fastapi import Depends

from integrations.amocrm.webhooks.models import AmoCRMWebhook
from integrations.postgres.amocrm.enums import PostgresAmoCRMTable
from integrations.postgres.amocrm.events.leads.upserts.enums import (
    PostgresAmoCRMLeadUpsertEventColumn,
)
from integrations.postgres.amocrm.events.leads.upserts.models import (
    PostgresAmoCRMLeadUpsertEvent,
)
from integrations.postgres.amocrm.tasks.leads.links.enums import (
    PostgresAmoCRMLeadLinkTaskColumn,
)
from integrations.postgres.amocrm.tasks.leads.links.models import (
    PostgresAmoCRMLeadLinkTask,
)
from integrations.postgres.session import PostgresSession
from integrations.postgres.tasks.enums import (
    PostgresTaskStatus,
    PostgresTaskType,
)

from api.v1.depends import get_postgres_session

from .depends import get_webhook

logger = logging.getLogger(__name__)


async def on_webhook(
    webhook: AmoCRMWebhook = Depends(get_webhook),
    session: PostgresSession = Depends(get_postgres_session),
) -> None:
    if webhook.leads is None:
        return None

    webhook_lead_ids = {
        lead.id
        for leads in (webhook.leads.add, webhook.leads.update)
        if leads is not None
        for lead in leads
    }

    if not webhook_lead_ids:
        return None

    async with session.transaction():
        events_query = f"""
            INSERT INTO {PostgresAmoCRMTable.LEAD_UPSERT_EVENTS} (
                {PostgresAmoCRMLeadUpsertEventColumn.LEAD_ID}
            )
            SELECT {PostgresAmoCRMLeadUpsertEventColumn.LEAD_ID}
            FROM UNNEST($1::BIGINT[]) AS events(
                {PostgresAmoCRMLeadUpsertEventColumn.LEAD_ID}
            )
            RETURNING *
        """

        events = await session.fetch(
            PostgresAmoCRMLeadUpsertEvent,
            events_query,
            [*webhook_lead_ids],
        )

        event_lead_ids = {event.lead_id for event in events}

        active_tasks_query = f"""
            SELECT *
            FROM {PostgresAmoCRMTable.LEAD_LINK_TASKS}
            WHERE {PostgresAmoCRMLeadLinkTaskColumn.LEAD_ID} = ANY($1::BIGINT[])
              AND {PostgresAmoCRMLeadLinkTaskColumn.STATUS} NOT IN (
                  '{PostgresTaskStatus.SUCCESS}'::{PostgresTaskType.STATUS},
                  '{PostgresTaskStatus.FAILURE}'::{PostgresTaskType.STATUS}
              )
        """

        active_tasks = await session.fetch(
            PostgresAmoCRMLeadLinkTask,
            active_tasks_query,
            [*event_lead_ids],
        )

        active_task_lead_ids = {
            task.lead_id 
            for task in active_tasks
        }

        pending_task_lead_ids = (
            event_lead_ids - 
            active_task_lead_ids
        )

        pending_tasks_query = f"""
            INSERT INTO {PostgresAmoCRMTable.LEAD_LINK_TASKS} (
                {PostgresAmoCRMLeadLinkTaskColumn.LEAD_ID}
            )
            SELECT tasks.{PostgresAmoCRMLeadLinkTaskColumn.LEAD_ID}
            FROM UNNEST($1::BIGINT[]) AS tasks(
                {PostgresAmoCRMLeadLinkTaskColumn.LEAD_ID}
            )
            ON CONFLICT DO NOTHING
            
            RETURNING *
        """

        pending_tasks = await session.fetch(
            PostgresAmoCRMLeadLinkTask,
            pending_tasks_query,
            [*pending_task_lead_ids],
        )

        logger.info(
            "amocrm.webhook ✅ Stored %s AmoCRM lead upsert events",
            len(events),
        )

        logger.info(
            "amocrm.webhook ✅ Created %s AmoCRM lead link tasks",
            len(pending_tasks),
        )

    return None
