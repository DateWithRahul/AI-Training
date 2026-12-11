from pydantic import BaseModel, ConfigDict, field_validator


class RecordBase(BaseModel):
    employee_name: str
    department: str
    leave_type: str
    number_of_days: int
    approval_status: str

    @field_validator("number_of_days")
    @classmethod
    def check_days(cls, value):
        if not 1 <= value <= 30:
            raise ValueError("number_of_days must be between 1 and 30")
        return value

    @field_validator("approval_status")
    @classmethod
    def check_status(cls, value):
        if value not in ["Pending", "Approved", "Rejected"]:
            raise ValueError("approval_status must be Pending, Approved, or Rejected")
        return value


class RecordCreate(RecordBase):
    pass


class RecordUpdate(RecordBase):
    pass


class RecordResponse(RecordBase):
    model_config = ConfigDict(from_attributes=True)
    leave_id: int
