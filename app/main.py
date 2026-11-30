from fastapi import FastAPI

from api.v1 import router as v1_router

app = FastAPI(
    title="GooseNest amoCRM to Warehouse",
)

app.include_router(v1_router)
