from fastapi import APIRouter

from .sync import router as sync_router

__all__ = ["router"]

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"],
)

router.include_router(sync_router)
