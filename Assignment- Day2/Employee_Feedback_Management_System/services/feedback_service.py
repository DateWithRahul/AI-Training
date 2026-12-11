from sqlalchemy.orm import Session
from models.feedback_model import EmployeeFeedback
from schema.feedback_schema import FeedbackCreate, FeedbackUpdate


def create_feedback(db: Session, feedback: FeedbackCreate):
    record = EmployeeFeedback(**feedback.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_all_feedback(db: Session):
    return db.query(EmployeeFeedback).all()


def get_feedback_by_id(db: Session, feedback_id: int):
    return db.query(EmployeeFeedback).filter(
        EmployeeFeedback.feedback_id == feedback_id
    ).first()


def get_feedback_by_department(db: Session, department: str):
    return db.query(EmployeeFeedback).filter(
        EmployeeFeedback.department == department
    ).all()


def update_feedback(db: Session, feedback_id: int, feedback: FeedbackUpdate):
    record = get_feedback_by_id(db, feedback_id)
    if record is None:
        return None

    record.rating = feedback.rating
    record.comments = feedback.comments
    db.commit()
    db.refresh(record)
    return record


def delete_feedback(db: Session, feedback_id: int):
    record = get_feedback_by_id(db, feedback_id)
    if record is None:
        return False

    db.delete(record)
    db.commit()
    return True
