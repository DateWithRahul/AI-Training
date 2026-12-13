# it validates incoming jason payloads checking email format via email-validator, string lengths and positive salaries and formats API
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

# shared fields
class EmployeeBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, examples=["Rohan Verma"])
    email: EmailStr = Field(...,examples=["rohan01@outlook.com"])
    department: str = Field(..., min_length=2,max_length=100,examples=['IT'])
    salary: float = Field(...,gt=0,examples=[65000.00])


# schema for POST request
class EmployeeCreate(EmployeeBase):
    pass

# schema for put request(partial updates allowed)

class EmployeeUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=100)
    email: Optional[EmailStr] =None
    department: Optional[str] = Field(None, min_length=2, max_length=100, )
    salary: Optional[float] = Field(None, gt=0)

# schema for API responses
class EmployeeResponse(EmployeeBase):
    id: int