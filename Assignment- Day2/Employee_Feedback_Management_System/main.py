import os
from dotenv import load_dotenv
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database.db_connection import Base, engine, get_db
from models.feedback_model import EmployeeFeedback
from schema.feedback_schema import FeedbackCreate, FeedbackUpdate, FeedbackResponse
from services import feedback_service

load_dotenv()
Base.metadata.create_all(bind=engine)

app = FastAPI(title=os.getenv("APP_NAME", "Employee Feedback Management System"))


@app.post("/feedback", response_model=FeedbackResponse, status_code=201)
def create_feedback(feedback: FeedbackCreate, db: Session = Depends(get_db)):
    return feedback_service.create_feedback(db, feedback)


@app.get("/feedback", response_model=list[FeedbackResponse])
def get_all_feedback(db: Session = Depends(get_db)):
    return feedback_service.get_all_feedback(db)


@app.get("/feedback/department/{department}", response_model=list[FeedbackResponse])
def get_feedback_by_department(department: str, db: Session = Depends(get_db)):
    return feedback_service.get_feedback_by_department(db, department)


@app.get("/feedback/{feedback_id}", response_model=FeedbackResponse)
def get_feedback(feedback_id: int, db: Session = Depends(get_db)):
    record = feedback_service.get_feedback_by_id(db, feedback_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Feedback not found")
    return record


@app.put("/feedback/{feedback_id}", response_model=FeedbackResponse)
def update_feedback(
    feedback_id: int,
    feedback: FeedbackUpdate,
    db: Session = Depends(get_db)
):
    record = feedback_service.update_feedback(db, feedback_id, feedback)
    if record is None:
        raise HTTPException(status_code=404, detail="Feedback not found")
    return record


@app.delete("/feedback/{feedback_id}")
def delete_feedback(feedback_id: int, db: Session = Depends(get_db)):
    deleted = feedback_service.delete_feedback(db, feedback_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Feedback not found")
    return {"message": "Feedback deleted successfully"}
