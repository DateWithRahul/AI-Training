from pydantic import BaseModel, Field, ConfigDict


class FeedbackCreate(BaseModel):
    employee_name: str
    department: str
    feedback_category: str
    rating: int = Field(ge=1, le=5)
    comments: str


class FeedbackUpdate(BaseModel):
    rating: int = Field(ge=1, le=5)
    comments: str


class FeedbackResponse(BaseModel):
    feedback_id: int
    employee_name: str
    department: str
    feedback_category: str
    rating: int
    comments: str

    model_config = ConfigDict(from_attributes=True)
