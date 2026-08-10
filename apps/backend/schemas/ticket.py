from enum import Enum
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, field_validator


class Category(str, Enum):
    HARDWARE = "Hardware"
    SOFTWARE = "Software"
    NETWORK = "Network"
    ACCOUNT = "Account"


class Priority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class Status(str, Enum):
    OPEN = "Open"
    IN_PROGRESS = "In Progress"
    RESOLVED = "Resolved"


TicketId = Annotated[
    str,
    StringConstraints(pattern=r"^TKT-(?:00[1-9]|0[1-9]\d|[1-9]\d{2})$"),
]


class TicketCreate(BaseModel):
    model_config = ConfigDict(extra="ignore")

    title: str
    description: str
    category: Category
    priority: Priority

    @field_validator("title", "description")
    @classmethod
    def reject_blank_text(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("must not be blank")
        return value


class TicketStatusUpdate(BaseModel):
    model_config = ConfigDict(extra="ignore")

    status: Status


class TicketRead(BaseModel):
    model_config = ConfigDict(extra="ignore")

    id: TicketId
    title: str
    description: str
    category: Category
    priority: Priority
    status: Status


class SummaryResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    open_count: int = Field(alias="Open", ge=0)
    in_progress_count: int = Field(alias="In Progress", ge=0)
    resolved_count: int = Field(alias="Resolved", ge=0)
