from pydantic import BaseModel, Field
from typing import Literal
from datetime import date

class ChildCreate(BaseModel):
    patient_name: str = Field(min_length=2)
    consultation_fee: float = Field(gt=0)
    appointment_date: date
    doctor_id: int
    status: Literal['Active', 'Inactive'] = 'Active'

class ChildUpdate(BaseModel):
    patient_name: str | None = Field(default=None, min_length=2)
    consultation_fee: float | None = Field(default=None, gt=0)
    appointment_date: date | None = None
    doctor_id: int | None = None
    status: Literal['Active', 'Inactive'] | None = None
