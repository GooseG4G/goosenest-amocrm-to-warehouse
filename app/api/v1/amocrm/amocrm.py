from fastapi import APIRouter

from .webhooks import router as webhooks_router

__all__ = ["router"]

router = APIRouter(
    prefix="/amocrm",
    tags=["amocrm"],
)

router.include_router(webhooks_router)
