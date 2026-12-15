from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class ServiceCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    description: str | None = None
    status: Literal["online", "offline", "degraded"] = "online"


class ServiceUpdate(BaseModel):
    description: str | None = None
    status: Literal["online", "offline", "degraded"] | None = None


class ServiceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    status: str
    created_at: datetime
