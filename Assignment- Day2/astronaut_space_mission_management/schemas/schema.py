from pydantic import BaseModel, ConfigDict, field_validator


class RecordBase(BaseModel):
    astronaut_name: str
    mission_name: str
    destination: str
    mission_duration: int
    mission_status: str

    @field_validator("mission_duration")
    @classmethod
    def check_duration(cls, value):
        if value <= 0:
            raise ValueError("mission_duration must be greater than zero")
        return value

    @field_validator("mission_status")
    @classmethod
    def check_status(cls, value):
        if value not in ["Planned", "Active", "Completed"]:
            raise ValueError("mission_status must be Planned, Active, or Completed")
        return value


class RecordCreate(RecordBase):
    pass


class RecordUpdate(RecordBase):
    pass


class RecordResponse(RecordBase):
    model_config = ConfigDict(from_attributes=True)
    mission_id: int
