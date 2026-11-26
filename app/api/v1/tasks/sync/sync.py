from fastapi import APIRouter

__all__ = ["router"]

router = APIRouter(
    prefix="/sync",
    tags=["tasks.sync"],
)
