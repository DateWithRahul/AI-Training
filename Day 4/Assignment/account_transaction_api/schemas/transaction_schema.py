from pydantic import BaseModel, Field
from typing import Literal
from datetime import date

class ChildCreate(BaseModel):
    transaction_reference: str = Field(min_length=2)
    amount: float = Field(gt=0)
    transaction_type: str = Field(min_length=2)
    account_id: int
    status: Literal['Active', 'Inactive'] = 'Active'

class ChildUpdate(BaseModel):
    transaction_reference: str | None = Field(default=None, min_length=2)
    amount: float | None = Field(default=None, gt=0)
    transaction_type: str | None = Field(default=None, min_length=2)
    account_id: int | None = None
    status: Literal['Active', 'Inactive'] | None = None
