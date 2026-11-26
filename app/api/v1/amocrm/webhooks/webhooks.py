from fastapi import APIRouter

router = APIRouter(
    prefix="/webhooks",
    tags=["amocrm.webhooks"],
)

__all__ = ["router"]

