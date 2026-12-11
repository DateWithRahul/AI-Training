from fastapi import HTTPException
from sqlalchemy.orm import Session

from models.model import ConstructionProject
from schemas.schema import RecordCreate, RecordUpdate


def create_record(db: Session, data: RecordCreate):
    record = ConstructionProject(**data.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_all_records(db: Session):
    return db.query(ConstructionProject).all()


def get_record_by_id(db: Session, record_id: int):
    record = db.query(ConstructionProject).filter(
        ConstructionProject.project_id == record_id
    ).first()
    if record is None:
        raise HTTPException(status_code=404, detail="Record not found")
    return record


def update_record(db: Session, record_id: int, data: RecordUpdate):
    record = get_record_by_id(db, record_id)
    for field, value in data.model_dump().items():
        setattr(record, field, value)
    db.commit()
    db.refresh(record)
    return record


def delete_record(db: Session, record_id: int):
    record = get_record_by_id(db, record_id)
    db.delete(record)
    db.commit()
    return {"message": "Record deleted successfully"}


def get_projects_below_50(db: Session):
    return db.query(ConstructionProject).filter(ConstructionProject.completion_percentage < 50).all()
