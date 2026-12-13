from pydantic import BaseModel, Field
from typing import Literal
from datetime import date

class ChildCreate(BaseModel):
    product_name: str = Field(min_length=2)
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    brand: str = Field(min_length=2)
    category_id: int
    status: Literal['Active', 'Inactive'] = 'Active'

class ChildUpdate(BaseModel):
    product_name: str | None = Field(default=None, min_length=2)
    price: float | None = Field(default=None, gt=0)
    quantity: int | None = Field(default=None, ge=0)
    brand: str | None = Field(default=None, min_length=2)
    category_id: int | None = None
    status: Literal['Active', 'Inactive'] | None = None
