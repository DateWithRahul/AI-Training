from pydantic import BaseModel, Field
from typing import Literal
from datetime import date

class ParentCreate(BaseModel):
    doctor_name: str = Field(min_length=2)
    description: str | None = None
    status: Literal['Active', 'Inactive'] = 'Active'

class ParentUpdate(BaseModel):
    doctor_name: str | None = Field(default=None, min_length=2)
    description: str | None = None
    status: Literal['Active', 'Inactive'] | None = None
