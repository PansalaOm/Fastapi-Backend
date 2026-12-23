"""Request and response shapes for service desk tickets."""

from datetime import datetime
from typing import Annotated, Literal

from pydantic import BaseModel, StringConstraints

Priority = Literal["low", "medium", "high"]
TicketStatus = Literal["open", "in_progress", "resolved", "closed"]
Subject = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=255)]


class TicketCreate(BaseModel):
    subject: Subject
    description: str = ""
    priority: Priority = "medium"


class TicketUpdate(BaseModel):
    subject: Subject | None = None
    description: str | None = None
    priority: Priority | None = None
    status: TicketStatus | None = None


class TicketOut(TicketCreate):
    id: int
    status: TicketStatus
    created_at: datetime
