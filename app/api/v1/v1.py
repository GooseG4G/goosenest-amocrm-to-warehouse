from fastapi import APIRouter

from .amocrm import router as amocrm_router
from .tasks import router as tasks_router

__all__ = ["router"]

router = APIRouter(
    prefix="/api/v1",
)

router.include_router(amocrm_router)
router.include_router(tasks_router)
