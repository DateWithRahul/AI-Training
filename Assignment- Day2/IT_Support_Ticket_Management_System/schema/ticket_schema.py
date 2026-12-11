from typing import Literal
from pydantic import BaseModel, ConfigDict


class TicketCreate(BaseModel):
    employee_name: str
    issue_category: str
    description: str
    priority: Literal["Low", "Medium", "High"]
    status: Literal["Open", "In Progress", "Resolved"] = "Open"


class TicketStatusUpdate(BaseModel):
    status: Literal["Open", "In Progress", "Resolved"]


class TicketResponse(BaseModel):
    ticket_id: int
    employee_name: str
    issue_category: str
    description: str
    priority: str
    status: str

    model_config = ConfigDict(from_attributes=True)
