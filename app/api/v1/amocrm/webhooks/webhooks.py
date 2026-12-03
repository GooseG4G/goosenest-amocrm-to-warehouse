import logging
from typing import Annotated

from fastapi import Depends

from .depends import get_amocrm_webhook
from ...depends import get_postgres_session

from integrations.postgres.session import PostgresSession

from integrations.postgres.tasks.enums import (
    PostgresTaskType,
    PostgresTaskStatus,
)

from integrations.postgres.tasks.models import PostgresTaskId
from integrations.postgres.amocrm.leads.models import PostgresAmoCRMLeadId

from integrations.amocrm.webhooks.models import AmoCRMWebhook
from integrations.postgres.amocrm.enums import PostgresAmoCRMTable

from integrations.postgres.amocrm.tasks.leads.links.enums import PostgresAmoCRMLeadLinkTaskColumn
from integrations.postgres.amocrm.events.leads.upserts.enums import PostgresAmoCRMLeadUpsertEventColumn

from worker.amocrm.tasks.leads.links import link_lead

logger = logging.getLogger(__name__)


async def on_webhook(
    webhook: Annotated[AmoCRMWebhook, Depends(get_amocrm_webhook)],
    session: Annotated[PostgresSession, Depends(get_postgres_session)],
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
        upsert_events_query = f"""
            INSERT INTO {PostgresAmoCRMTable.LEAD_UPSERT_EVENTS} (
                {PostgresAmoCRMLeadUpsertEventColumn.LEAD_ID}
            )
            SELECT {PostgresAmoCRMLeadUpsertEventColumn.LEAD_ID}
            FROM UNNEST($1::BIGINT[]) AS events(
                {PostgresAmoCRMLeadUpsertEventColumn.LEAD_ID}
            )
            RETURNING {PostgresAmoCRMLeadUpsertEventColumn.LEAD_ID}
        """

        upsert_events = await session.fetch(
            PostgresAmoCRMLeadId,
            upsert_events_query,
            [*webhook_lead_ids],
        )

        if upsert_events:
            logger.info(
                "amocrm.webhook ✅ Stored %s AmoCRM lead upsert event(s)",
                len(upsert_events),
            )

        upsert_event_lead_ids = {
            event.lead_id
            for event in upsert_events
        }

        active_tasks_query = f"""
            SELECT {PostgresAmoCRMLeadLinkTaskColumn.LEAD_ID}
            FROM {PostgresAmoCRMTable.LEAD_LINK_TASKS}
            WHERE {PostgresAmoCRMLeadLinkTaskColumn.LEAD_ID} = ANY($1::BIGINT[])
              AND {PostgresAmoCRMLeadLinkTaskColumn.STATUS} NOT IN (
                  '{PostgresTaskStatus.SUCCESS}'::{PostgresTaskType.STATUS},
                  '{PostgresTaskStatus.FAILURE}'::{PostgresTaskType.STATUS}
              )
        """

        active_tasks = await session.fetch(
            PostgresAmoCRMLeadId,
            active_tasks_query,
            [*upsert_event_lead_ids],
        )

        active_task_lead_ids = {
            lead.lead_id
            for lead in active_tasks
        }

        pending_task_lead_ids = (
            upsert_event_lead_ids
            - active_task_lead_ids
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
            RETURNING {PostgresAmoCRMLeadLinkTaskColumn.TASK_ID}
        """

        pending_tasks = await session.fetch(
            PostgresTaskId,
            pending_tasks_query,
            [*pending_task_lead_ids],
        )

        if pending_tasks:
            logger.info(
                "amocrm.webhook ✅ Created %s AmoCRM lead link task(s)",
                len(pending_tasks),
            )

    for task in pending_tasks:
        link_lead.apply_async(
            args=[str(task.task_id)],
            task_id=str(task.task_id),
        )

    if pending_tasks:
        logger.info(
            "amocrm.webhook ✅ Dispatched %s AmoCRM lead link task(s)",
            len(pending_tasks),
        )

    return None
