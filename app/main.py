import logging

from fastapi import FastAPI
from contextlib import asynccontextmanager

from api.v1 import router as v1_router
from integrations.postgres import get_postgres_context

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)s %(name)s: %(message)s",
)

@asynccontextmanager
async def lifespan(_: FastAPI):
    context = get_postgres_context()

    await context.open()

    try:
        yield

    finally:
        await context.close()


app = FastAPI(
    title="GooseNest amoCRM to Warehouse",
    lifespan=lifespan,
)

app.include_router(v1_router)
