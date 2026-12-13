from pydantic import BaseModel, Field
from typing import Literal
from datetime import date

class ParentCreate(BaseModel):
    account_number: str = Field(min_length=2)
    description: str | None = None
    status: Literal['Active', 'Inactive'] = 'Active'

class ParentUpdate(BaseModel):
    account_number: str | None = Field(default=None, min_length=2)
    description: str | None = None
    status: Literal['Active', 'Inactive'] | None = None
