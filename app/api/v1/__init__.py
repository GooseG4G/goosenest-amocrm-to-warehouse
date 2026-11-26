from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .v1 import router as router

__all__ = ["router"]


def __getattr__(name: str) -> Any:
    if name == "router":
        from .v1 import router

        return router

    message = (
        f"module {__name__!r} "
        f"has no attribute {name!r}"
    )

    raise AttributeError(message)
