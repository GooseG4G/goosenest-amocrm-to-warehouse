from pydantic import BaseModel, ConfigDict

__all__ = ["AmoCRMEntity"]


class AmoCRMEntity(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
        serialize_by_alias=True,
    )




