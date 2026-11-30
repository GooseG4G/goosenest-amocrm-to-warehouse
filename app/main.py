import logging
from fastapi import FastAPI

from api.v1 import router as v1_router

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)s %(name)s: %(message)s",
)

app = FastAPI(title="GooseNest amoCRM to Warehouse")
app.include_router(v1_router)
