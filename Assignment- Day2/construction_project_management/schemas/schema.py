from pydantic import BaseModel, ConfigDict, field_validator


class RecordBase(BaseModel):
    project_name: str
    location: str
    project_manager: str
    budget: float
    completion_percentage: int

    @field_validator("budget")
    @classmethod
    def check_budget(cls, value):
        if value <= 0:
            raise ValueError("budget must be greater than zero")
        return value

    @field_validator("completion_percentage")
    @classmethod
    def check_completion(cls, value):
        if not 0 <= value <= 100:
            raise ValueError("completion_percentage must be between 0 and 100")
        return value


class RecordCreate(RecordBase):
    pass


class RecordUpdate(RecordBase):
    pass


class RecordResponse(RecordBase):
    model_config = ConfigDict(from_attributes=True)
    project_id: int
