import logging
from uuid import UUID

from ....loop import get_event_loop
from worker import worker


logger = logging.getLogger(__name__)


async def _link_lead(task_id: UUID) -> None:
    logger.info(
        "amocrm.leads.link Started lead link task %s",
        task_id,
    )

    return None


@worker.task(name="amocrm.leads.link")
def link_lead(task_id: str) -> None:
    get_event_loop().run_until_complete(
        _link_lead(UUID(task_id))
    )
