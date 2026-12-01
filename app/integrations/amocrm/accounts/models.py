from pydantic import Field
from typing import Any, Dict, Optional

from ..models import AmoCRMEntity

__all__ = ["AmoCRMAccountEntity"]


class AmoCRMAccountEntity(AmoCRMEntity):
    id: int = Field(
        ...,
        description="AmoCRM account id",
    )

    links: Optional[Dict[str, Any]] = Field(
        default=None,
        alias="_links",
        description="AmoCRM account links",
    )

    subdomain: str = Field(
        ...,
        description="AmoCRM account subdomain",
    )