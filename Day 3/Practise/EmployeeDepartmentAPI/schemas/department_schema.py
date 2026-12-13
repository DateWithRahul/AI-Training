from pydantic import BaseModel, ConfigDict, Field


class DepartmentBase(BaseModel):
    department_name: str = Field(
        min_length=2,
        max_length=100,
    )
    location: str = Field(
        default="Not specified",
        min_length=2,
        max_length=100,
    )


class DepartmentCreate(DepartmentBase):
    employee_id: int = Field(gt=0)
    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "department_name": "HR",
                    "employee_id": 1,
                }
            ]
        }
    )


class DepartmentUpdate(BaseModel):
    department_name: str | None = Field(default=None, min_length=2, max_length=100)
    location: str | None = Field(default=None, min_length=2, max_length=100)
    employee_id: int | None = Field(default=None, gt=0)


class DepartmentResponse(DepartmentCreate):
    department_id: int
    model_config = ConfigDict(
        from_attributes=True
    )