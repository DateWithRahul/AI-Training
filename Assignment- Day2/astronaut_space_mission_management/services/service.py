from fastapi import HTTPException
from sqlalchemy.orm import Session

from models.model import AstronautMission
from schemas.schema import RecordCreate, RecordUpdate


def create_record(db: Session, data: RecordCreate):
    record = AstronautMission(**data.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_all_records(db: Session):
    return db.query(AstronautMission).all()


def get_record_by_id(db: Session, record_id: int):
    record = db.query(AstronautMission).filter(
        AstronautMission.mission_id == record_id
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


def get_active_missions(db: Session):
    return db.query(AstronautMission).filter(AstronautMission.mission_status == "Active").all()
