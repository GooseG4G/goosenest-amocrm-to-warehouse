import asyncio

from celery.signals import (
    worker_process_init,
    worker_process_shutdown,
)

from kombu import Queue
from celery import Celery

from .loop import get_event_loop
from integrations.postgres import get_postgres_context

__all__ = ["worker"]


@worker_process_init.connect
def on_worker_init(**_) -> None:
    event_loop = get_event_loop()
    asyncio.set_event_loop(event_loop)

    event_loop.run_until_complete(
        get_postgres_context()
        .open()
    )


@worker_process_shutdown.connect
def on_worker_shutdown(**_) -> None:
    event_loop = get_event_loop()

    if event_loop.is_closed():
        return

    event_loop.run_until_complete(
        get_postgres_context()
        .close()
    )

    event_loop.close()


worker = Celery("amocrm-to-warehouse")

worker.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",

    task_acks_late=True,
    task_track_started=True,
    task_reject_on_worker_lost=True,

    imports=(
        "worker.amocrm.tasks.leads.links",
    ),

    task_queues=(
        Queue("default"),
    ),

    task_default_queue="default",

    task_routes={
        "amocrm.leads.link": {
            "queue": "default",
        },
    },
)
